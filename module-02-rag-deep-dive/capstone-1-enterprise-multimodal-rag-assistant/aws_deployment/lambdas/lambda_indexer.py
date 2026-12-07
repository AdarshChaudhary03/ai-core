import json
import os
import boto3
from opensearchpy import OpenSearch, RequestsHttpConnection
from requests_aws4auth import AWS4Auth

s3 = boto3.client('s3')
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

def get_titan_embedding(text: str) -> list:
    """Generate 1024-dimension text embeddings via Amazon Bedrock Titan Model."""
    body = json.dumps({"inputText": text})
    response = bedrock_runtime.invoke_model(
        body=body,
        modelId="amazon.titan-embed-text-v1",
        accept="application/json",
        contentType="application/json"
    )
    response_body = json.loads(response.get('body').read())
    return response_body.get('embedding')

def lambda_handler(event, context):
    """
    Triggered by SQS Queue when a new transcript JSON file is uploaded to S3.
    """
    records_processed = 0
    for record in event.get('Records', []):
        sqs_body = json.loads(record['body'])
        if 'Records' not in sqs_body:
            continue
            
        for s3_record in sqs_body['Records']:
            bucket_name = s3_record['s3']['bucket']['name']
            object_key = s3_record['s3']['object']['key']
            
            # Fetch transcript payload from S3
            response = s3.get_object(Bucket=bucket_name, Key=object_key)
            data = json.loads(response['Body'].read().decode('utf-8'))
            
            video_id = data['video_id']
            chunks = data['chunks']
            
            # Generate vectors and index into OpenSearch
            for idx, chunk_text in enumerate(chunks):
                vector = get_titan_embedding(chunk_text)
                doc = {
                    "video_id": video_id,
                    "chunk_id": f"{video_id}_{idx}",
                    "text": chunk_text,
                    "embedding": vector,
                    "s3_key": object_key
                }
                opensearch.index(index=INDEX_NAME, id=f"{video_id}_{idx}", body=doc)
                records_processed += 1
                
    return {
        "statusCode": 200,
        "body": json.dumps({"message": f"Successfully indexed {records_processed} transcript chunks into OpenSearch."})
    }
