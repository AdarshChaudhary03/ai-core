import json
import os
import boto3
from opensearchpy import OpenSearch, RequestsHttpConnection
from requests_aws4auth import AWS4Auth

bedrock_runtime = boto3.client('bedrock-runtime', region_name=os.environ.get('AWS_REGION', 'us-east-1'))
OPENSEARCH_HOST = os.environ.get('OPENSEARCH_HOST', 'localhost')
INDEX_NAME = os.environ.get('INDEX_NAME', 'youtube-transcripts')

region = os.environ.get('AWS_REGION', 'us-east-1')
service = 'es'
credentials = boto3.Session().get_credentials()
awsauth = AWS4Auth(credentials.access_key, credentials.secret_key, region, service, session_token=credentials.token)

opensearch = OpenSearch(
    hosts=[{'host': OPENSEARCH_HOST, 'port': 443}],
    http_auth=awsauth,
    use_ssl=True,
    verify_certs=True,
    connection_class=RequestsHttpConnection
)

def get_query_embedding(text: str) -> list:
    body = json.dumps({"inputText": text})
    res = bedrock_runtime.invoke_model(
        body=body,
        modelId="amazon.titan-embed-text-v1",
        accept="application/json",
        contentType="application/json"
    )
    return json.loads(res['body'].read())['embedding']

def invoke_bedrock_llm(prompt: str) -> str:
    """Invoke Claude 3 Haiku or Titan LLM via Amazon Bedrock."""
    body = json.dumps({
        "anthropic_version": "bedrock-2023-05-31",
        "max_tokens": 512,
        "temperature": 0.2,
        "messages": [{"role": "user", "content": prompt}]
    })
    res = bedrock_runtime.invoke_model(
        body=body,
        modelId="anthropic.claude-3-haiku-20240307-v1:0",
        accept="application/json",
        contentType="application/json"
    )
    response_body = json.loads(res['body'].read())
    return response_body['content'][0]['text']

def lambda_handler(event, context):
    """
    API Gateway Handler for RAG Querying.
    Receives JSON: {"question": "...", "video_id": "..."}
    Performs OpenSearch KNN vector retrieval + Bedrock LLM generation.
    """
    try:
        body = json.loads(event.get('body', '{}')) if isinstance(event.get('body'), str) else event.get('body', {})
        question = body.get('question', '')
        video_id = body.get('video_id', None)

        if not question:
            return {
                "statusCode": 400,
                "headers": {"Access-Control-Allow-Origin": "*", "Content-Type": "application/json"},
                "body": json.dumps({"error": "Question field is required"})
            }

        # 1. Generate Question Vector Embedding
        query_vector = get_query_embedding(question)

        # 2. Query OpenSearch Vector Store
        search_query = {
            "size": 4,
            "query": {
                "knn": {
                    "embedding": {
                        "vector": query_vector,
                        "k": 4
                    }
                }
            }
        }
        
        if video_id:
            search_query["query"] = {
                "bool": {
                    "must": [
                        {"term": {"video_id.keyword": video_id}}
                    ],
                    "filter": {
                        "knn": {
                            "embedding": {
                                "vector": query_vector,
                                "k": 4
                            }
                        }
                    }
                }
            }

        opensearch_res = opensearch.search(index=INDEX_NAME, body=search_query)
        hits = opensearch_res['hits']['hits']
        context_chunks = [h['_source']['text'] for h in hits]
        context_str = "\n\n".join(context_chunks) if context_chunks else "No relevant context found."

        # 3. Construct Augmented Prompt
        prompt = f"""You are a helpful and accurate YouTube Video Chatbot assistant.
Answer the question ONLY using the provided transcript context below.
If the context does not contain enough information, reply: "I don't know based on this video."

Transcript Context:
{context_str}

User Question: {question}

Helpful Answer:"""

        # 4. Generate LLM Output
        answer = invoke_bedrock_llm(prompt)

        return {
            "statusCode": 200,
            "headers": {
                "Access-Control-Allow-Origin": "*",
                "Content-Type": "application/json"
            },
            "body": json.dumps({
                "question": question,
                "answer": answer,
                "sources": context_chunks
            })
        }
    except Exception as e:
        return {
            "statusCode": 500,
            "headers": {"Access-Control-Allow-Origin": "*", "Content-Type": "application/json"},
            "body": json.dumps({"error": str(e)})
        }
