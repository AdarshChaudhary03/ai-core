# 🚀 Ultimate Guide: Building & Deploying a Production YouTube Chatbot RAG on AWS

> **Video Recording & Implementation Playbook**  
> *A step-by-step blueprint to build, deploy, and publicly expose an asynchronous, serverless Retrieval-Augmented Generation (RAG) system on AWS.*

---

## 📌 Table of Contents
1. [Architecture Overview & Workflow](#1-architecture-overview--workflow)
2. [AWS Free Tier vs. Paid Services Cost Matrix](#2-aws-free-tier-vs-paid-services-cost-matrix)
3. [100% Free-Tier / $0 Alternative Architecture](#3-100-free-tier--0-alternative-architecture)
4. [Step-by-Step Infrastructure & Code Walkthrough](#4-step-by-step-infrastructure--code-walkthrough)
   - [Phase 1: S3 & SQS Event-Driven Pipeline](#phase-1-s3--sqs-event-driven-pipeline)
   - [Phase 2: Lambda Functions (Indexer, Deleter, Retriever)](#phase-2-lambda-functions-indexer-deleter-retriever)
   - [Phase 3: AWS OpenSearch & Bedrock Integration](#phase-3-aws-opensearch--bedrock-integration)
   - [Phase 4: API Gateway & Security Setup](#phase-4-api-gateway--security-setup)
   - [Phase 5: Frontend Streamlit Application on EC2](#phase-5-frontend-streamlit-application-on-ec2)
5. [Infrastructure as Code (Terraform Setup)](#5-infrastructure-as-code-terraform-setup)
6. [Public Exposure & Domain Binding](#6-public-exposure--domain-binding)
7. [YouTube Video Script & Recording Blueprint](#7-youtube-video-script--recording-blueprint)

---

## 1. Architecture Overview & Workflow

The YouTube RAG application is built using an asynchronous, event-driven microservices architecture on AWS.

```
[User / Browser] ──► [EC2: Streamlit Web App / CloudFront SPA]
                             │
                             ├──► [1. Upload / Submit Video ID] ──► [Amazon S3 Bucket]
                             │                                             │
                             │                                     [Put / Delete Events]
                             │                                             ▼
                             │                                      [Amazon SQS Queue]
                             │                                             │
                             │                     ┌───────────────────────┴───────────────────────┐
                             │                     ▼                                               ▼
                             │       [Lambda: Indexer & Embedder]                     [Lambda: Vector Deleter]
                             │                     │                                               │
                             │         (Bedrock Titan Embeddings)                                  │
                             │                     │                                               │
                             │                     └───────────────┬───────────────────────────────┘
                             │                                     ▼
                             │                        [Amazon OpenSearch Service]
                             │                                     ▲
                             │                                     │ (Vector Search)
                             └──► [2. Query] ──► [API Gateway] ────┼──► [Lambda: Retriever]
                                                                   │
                                                                   └──► [Amazon Bedrock FM (Claude / Titan)]
```

### Complete End-to-End Execution Flow:

1. **Transcript Ingestion**:
   - User inputs a YouTube URL/ID in the frontend UI.
   - The frontend extracts the transcript using `youtube_transcript_api` and uploads a JSON payload to an **Amazon S3 Bucket** (`s3://youtube-rag-transcripts/`).

2. **Asynchronous Vector Indexing**:
   - S3 triggers an event notification sent to an **Amazon SQS Queue**.
   - SQS triggers the **Lambda for Embedding & Indexing**.
   - Lambda splits transcript into chunks, calls **Amazon Bedrock (Titan Text Embeddings)** to generate 1024-dim vectors, and stores vectors + metadata in **Amazon OpenSearch Service**.

3. **Asynchronous Document Deletion**:
   - If a video transcript JSON is deleted from S3, an S3 `ObjectRemoved` event pushes a message to the SQS Deletion Queue.
   - **Lambda for Deletion** triggers and deletes all associated vectors from OpenSearch.

4. **Real-time RAG Querying**:
   - User asks a question in the chat interface.
   - Frontend sends an HTTP POST request to **Amazon API Gateway**.
   - API Gateway triggers **Lambda for Retrieving**.
   - Query Lambda embeds the question via Bedrock Titan, searches top-$k$ context chunks in OpenSearch, constructs an augmented prompt, and calls **Amazon Bedrock (Claude 3 Haiku / Titan Text G1)** for grounded response generation.

---

## 2. AWS Free Tier vs. Paid Services Cost Matrix

Understanding costs is essential when demonstrating AWS deployments in a tutorial. Here is the exact breakdown of pricing for every service in this architecture:

| AWS Service | Free Tier Eligibility | Estimated Monthly Cost (Dev/Demo) | Cost Drivers |
| :--- | :--- | :--- | :--- |
| **Amazon EC2 (`t2.micro` / `t3.micro`)** | 🟢 **100% Free** (750 hours/month for 12 months) | $0.00 | Compute runtime |
| **Amazon S3** | 🟢 **100% Free** (5 GB storage, 20,000 GET, 2,000 PUT requests) | $0.00 | Storage & HTTP requests |
| **AWS Lambda** | 🟢 **100% Free** (1 Million requests + 3.2M sec compute time/month forever) | $0.00 | Executions & memory time |
| **Amazon SQS** | 🟢 **100% Free** (1 Million requests/month forever) | $0.00 | Queue requests |
| **Amazon API Gateway** | 🟢 **100% Free** (1 Million HTTP API calls/month for 12 months) | $0.00 | API calls |
| **AWS Systems Manager Parameter Store** | 🟢 **100% Free** (Standard parameters) | $0.00 | Parameter storage |
| **Amazon Bedrock (Titan Embeddings)** | 🟡 **Pay-as-you-go** (No free tier, but extremely cheap) | ~$0.01 - $0.05 | $0.0001 per 1,000 input tokens |
| **Amazon Bedrock (Claude 3 Haiku / Titan LLM)** | 🟡 **Pay-as-you-go** (No free tier) | ~$0.05 - $0.20 | $0.00025 / 1k input tokens, $0.00125 / 1k output |
| **Amazon OpenSearch Service** | 🔴 **PAID SERVICE** (No free tier for OpenSearch Serverless; Managed cluster ~$0.032/hr minimum for `t3.small.search`) | ~$25 - $70 / month | Instance hours & storage (ECU/OCU units) |

> ⚠️ **Key Takeaway**: The primary cost driver in this architecture is **Amazon OpenSearch Service**. Running an OpenSearch domain or OpenSearch Serverless collection continuously will incur **$25 to $70+ per month**.

---

## 3. 100% Free-Tier / $0 Alternative Architecture

If you or your viewers want to build and deploy this exact YouTube Chatbot RAG **without spending a single cent ($0.00 total cost)**, substitute OpenSearch and Bedrock with the following zero-cost alternatives:

```
[AWS S3 + SQS + Lambda + EC2 (Free Tier)] ──► [Pinecone Vector DB (Free Tier)] ──► [Google Gemini API (Free Tier)]
```

### Free-Tier Replacement Table:

| AWS Component | $0 Free-Tier Alternative | Free Limit Details |
| :--- | :--- | :--- |
| **Amazon OpenSearch Service** | **Pinecone Serverless** OR **FAISS on EC2** OR **Supabase (pgvector)** | Pinecone: 1 free index, 100k vectors free forever.<br>FAISS: 100% free local memory on EC2 `t2.micro`. |
| **Amazon Bedrock (Embeddings)** | **Google Gemini Embeddings** (`models/text-embedding-004`) | Free Tier: 1,500 requests per day via `langchain-google-genai`. |
| **Amazon Bedrock (LLM)** | **Google Gemini 2.5 Flash** (`gemini-2.5-flash`) | Free Tier: 15 Requests Per Minute (RPM), 1,000,000 Tokens Per Minute (TPM). |
| **AWS EC2 Hosting** | **AWS EC2 `t2.micro`** OR **Streamlit Community Cloud** | EC2: 750 free hours/month.<br>Streamlit Cloud: 100% Free public hosting. |

---

## 4. Step-by-Step Infrastructure & Code Walkthrough

### Phase 1: S3 & SQS Event-Driven Pipeline

1. Create S3 Bucket `youtube-rag-transcripts-<your-account-id>`:
   ```bash
   aws s3 mb s3://youtube-rag-transcripts-1234567890 --region us-east-1
   ```

2. Create SQS Queue for Ingestion:
   ```bash
   aws sqs create-queue --queue-name youtube-ingest-queue
   ```

3. Create SQS Queue for Deletion:
   ```bash
   aws sqs create-queue --queue-name youtube-delete-queue
   ```

4. Configure S3 Event Notifications to route `s3:ObjectCreated:*` to Ingest SQS and `s3:ObjectRemoved:*` to Delete SQS.

---

### Phase 2: Lambda Functions (Indexer, Deleter, Retriever)

#### 1️⃣ Indexing Lambda (`aws_deployment/lambdas/lambda_indexer.py`)
```python
import json
import os
import boto3
from opensearchpy import OpenSearch, RequestsHttpConnection
from requests_aws4auth import AWS4Auth

s3 = boto3.client('s3')
bedrock_runtime = boto3.client('bedrock-runtime', region_name='us-east-1')

OPENSEARCH_HOST = os.environ['OPENSEARCH_HOST'] # e.g. search-domain.us-east-1.es.amazonaws.com
INDEX_NAME = os.environ.get('INDEX_NAME', 'youtube-transcripts')

region = 'us-east-1'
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

def get_titan_embedding(text):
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
    for record in event['Records']:
        # Parse SQS message containing S3 payload info
        sqs_body = json.loads(record['body'])
        if 'Records' not in sqs_body:
            continue
            
        for s3_record in sqs_body['Records']:
            bucket_name = s3_record['s3']['bucket']['name']
            object_key = s3_record['s3']['object']['key']
            
            # Fetch object from S3
            response = s3.get_object(Bucket=bucket_name, Key=object_key)
            data = json.loads(response['Body'].read().decode('utf-8'))
            
            video_id = data['video_id']
            chunks = data['chunks']
            
            # Index each chunk into OpenSearch with embedding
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
                
    return {"statusCode": 200, "body": json.dumps("Indexing complete")}
```

#### 2️⃣ Deletion Lambda (`aws_deployment/lambdas/lambda_deleter.py`)
```python
import json
import os
import boto3
from opensearchpy import OpenSearch, RequestsHttpConnection
from requests_aws4auth import AWS4Auth

OPENSEARCH_HOST = os.environ['OPENSEARCH_HOST']
INDEX_NAME = os.environ.get('INDEX_NAME', 'youtube-transcripts')

region = 'us-east-1'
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

def lambda_handler(event, context):
    for record in event['Records']:
        sqs_body = json.loads(record['body'])
        if 'Records' not in sqs_body:
            continue
            
        for s3_record in sqs_body['Records']:
            object_key = s3_record['s3']['object']['key']
            
            # Delete all documents matching the s3_key
            query = {
                "query": {
                    "term": {
                        "s3_key.keyword": object_key
                    }
                }
            }
            opensearch.delete_by_query(index=INDEX_NAME, body=query)
            
    return {"statusCode": 200, "body": json.dumps("Deletion complete")}
```

#### 3️⃣ Query & Retrieval Lambda (`aws_deployment/lambdas/lambda_retriever.py`)
```python
import json
import os
import boto3
from opensearchpy import OpenSearch, RequestsHttpConnection
from requests_aws4auth import AWS4Auth

bedrock_runtime = boto3.client('bedrock-runtime', region_name='us-east-1')
OPENSEARCH_HOST = os.environ['OPENSEARCH_HOST']
INDEX_NAME = os.environ.get('INDEX_NAME', 'youtube-transcripts')

region = 'us-east-1'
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

def get_embedding(text):
    body = json.dumps({"inputText": text})
    res = bedrock_runtime.invoke_model(
        body=body, modelId="amazon.titan-embed-text-v1",
        accept="application/json", contentType="application/json"
    )
    return json.loads(res['body'].read())['embedding']

def generate_answer(prompt):
    # Using Anthropic Claude 3 Haiku or Titan Text
    body = json.dumps({
        "anthropic_version": "bedrock-2023-05-31",
        "max_tokens": 512,
        "temperature": 0.2,
        "messages": [{"role": "user", "content": prompt}]
    })
    res = bedrock_runtime.invoke_model(
        body=body, modelId="anthropic.claude-3-haiku-20240307-v1:0",
        accept="application/json", contentType="application/json"
    )
    response_body = json.loads(res['body'].read())
    return response_body['content'][0]['text']

def lambda_handler(event, context):
    try:
        body = json.loads(event.get('body', '{}'))
        question = body.get('question', '')
        video_id = body.get('video_id', None)

        if not question:
            return {"statusCode": 400, "body": json.dumps({"error": "Question is required"})}

        # 1. Embed query
        query_vector = get_embedding(question)

        # 2. OpenSearch Vector Search (KNN)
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

        response = opensearch.search(index=INDEX_NAME, body=search_query)
        hits = response['hits']['hits']
        context_text = "\n\n".join([h['_source']['text'] for h in hits])

        if not context_text:
            context_text = "No relevant transcript context found."

        # 3. Construct Augmented Prompt
        prompt = f"""You are a helpful YouTube Chatbot assistant. Answer the question strictly using the video transcript context below.
If the context does not contain the answer, reply "I don't know based on this video."

Context:
{context_text}

Question: {question}
Answer:"""

        # 4. Generate LLM Answer
        answer = generate_answer(prompt)

        return {
            "statusCode": 200,
            "headers": {
                "Content-Type": "application/json",
                "Access-Control-Allow-Origin": "*"
            },
            "body": json.dumps({"answer": answer, "sources": [h['_source']['text'] for h in hits]})
        }
    except Exception as e:
        return {"statusCode": 500, "body": json.dumps({"error": str(e)})}
```

---

### Phase 3: AWS OpenSearch & Bedrock Integration

#### Enabling Bedrock Model Access:
1. Open **AWS Management Console** $\rightarrow$ **Amazon Bedrock** $\rightarrow$ **Model Access**.
2. Click **Modify Model Access** and enable:
   - `Amazon Titan Text Embeddings V1 / V2`
   - `Anthropic Claude 3 Haiku` or `Amazon Titan Text G1 - Express`.

#### OpenSearch Vector Index Setup:
Create k-NN Index mapping in OpenSearch via Dev Tools or CURL:
```json
PUT /youtube-transcripts
{
  "settings": {
    "index.knn": true
  },
  "mappings": {
    "properties": {
      "video_id": { "type": "keyword" },
      "s3_key": { "type": "keyword" },
      "text": { "type": "text" },
      "embedding": {
        "type": "knn_vector",
        "dimension": 1024,
        "method": {
          "name": "hnsw",
          "space_type": "cosinesimil",
          "engine": "nmslib"
        }
      }
    }
  }
}
```

---

### Phase 4: API Gateway & Security Setup

1. Create an HTTP API in API Gateway (`youtube-rag-api`).
2. Add Route: `POST /query` $\rightarrow$ Target: `lambda_retriever`.
3. Enable CORS (`*`) for public web app communication.
4. Deploy API to `$default` stage and copy the endpoint URL (e.g. `https://xyz123.execute-api.us-east-1.amazonaws.com/query`).

---

### Phase 5: Frontend Streamlit Application on EC2

#### Streamlit Application (`aws_deployment/frontend/app.py`):
```python
import streamlit as st
import requests
import boto3
import json
from youtube_transcript_api import YouTubeTranscriptApi
from langchain_text_splitters import RecursiveCharacterTextSplitter

st.set_page_config(page_title="🎥 AWS YouTube Chatbot RAG", layout="wide")

st.title("🎥 YouTube Video Chatbot (AWS RAG Pipeline)")
st.markdown("Enter a YouTube URL, ingest the transcript into AWS OpenSearch, and chat with Bedrock LLM!")

# Sidebar for AWS Settings
st.sidebar.header("⚙️ Configuration")
api_gateway_url = st.sidebar.text_input("API Gateway Endpoint URL", value="https://<your-api-id>.execute-api.us-east-1.amazonaws.com/query")
s3_bucket = st.sidebar.text_input("S3 Bucket Name", value="youtube-rag-transcripts-1234567890")

# Input Video
video_url = st.text_input("YouTube Video URL or Video ID", value="https://www.youtube.com/watch?v=yLq5XCGyH9c")

def extract_video_id(url):
    if "v=" in url:
        return url.split("v=")[1].split("&")[0]
    return url

video_id = extract_video_id(video_url)

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("1. Ingestion Pipeline")
    if st.button("📥 Fetch & Ingest Transcript to AWS S3"):
        with st.spinner("Fetching transcript..."):
            try:
                transcript_list = YouTubeTranscriptApi().get_transcript(video_id, languages=['en', 'hi'])
                full_text = " ".join([item['text'] for item in transcript_list])
                
                # Split transcript
                splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
                chunks = [doc.page_content for doc in splitter.create_documents([full_text])]
                
                # Upload payload to S3
                s3_client = boto3.client('s3')
                payload = {
                    "video_id": video_id,
                    "chunks": chunks
                }
                s3_key = f"transcripts/{video_id}.json"
                s3_client.put_object(
                    Bucket=s3_bucket,
                    Key=s3_key,
                    Body=json.dumps(payload),
                    ContentType="application/json"
                )
                
                st.success(f"✓ Uploaded {len(chunks)} chunks to s3://{s3_bucket}/{s3_key}")
                st.info("⚡ S3 Put Event triggered SQS ──► Indexer Lambda ──► OpenSearch Vector DB!")
            except Exception as e:
                st.error(f"Error: {e}")

with col2:
    st.subheader("2. Video Player & Transcript Preview")
    if video_id:
        st.video(f"https://www.youtube.com/watch?v={video_id}")

st.divider()
st.subheader("💬 Chat with YouTube Video")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

user_query = st.chat_input("Ask a question about the video...")

if user_query:
    st.session_state.messages.append({"role": "user", "content": user_query})
    with st.chat_message("user"):
        st.write(user_query)
        
    with st.chat_message("assistant"):
        with st.spinner("Querying API Gateway & Bedrock RAG..."):
            try:
                res = requests.post(
                    api_gateway_url,
                    json={"question": user_query, "video_id": video_id},
                    headers={"Content-Type": "application/json"}
                )
                if res.status_code == 200:
                    answer = res.json().get("answer", "No answer returned.")
                    st.write(answer)
                    st.session_state.messages.append({"role": "assistant", "content": answer})
                else:
                    st.error(f"API Error ({res.status_code}): {res.text}")
            except Exception as e:
                st.error(f"Request failed: {e}")
```

---

## 5. Infrastructure as Code (Terraform Setup)

You can provision all AWS infrastructure automatically using Terraform.

### `aws_deployment/main.tf`
```hcl
terraform {
  required_version = ">= 1.0.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = var.aws_region
}

variable "aws_region" {
  default = "us-east-1"
}

# 1. S3 Bucket for Transcripts
resource "aws_s3_bucket" "transcript_bucket" {
  bucket_prefix = "youtube-rag-transcripts-"
  force_destroy = true
}

# 2. SQS Ingestion Queue
resource "aws_sqs_queue" "ingest_queue" {
  name                      = "youtube-ingest-queue"
  message_retention_seconds = 86400
}

# 3. SQS Deletion Queue
resource "aws_sqs_queue" "delete_queue" {
  name                      = "youtube-delete-queue"
  message_retention_seconds = 86400
}

# 4. IAM Role for Lambda
resource "aws_iam_role" "lambda_exec_role" {
  name = "youtube_rag_lambda_role"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Action = "sts:AssumeRole"
      Effect = "Allow"
      Principal = {
        Service = "lambda.amazonaws.com"
      }
    }]
  })
}

resource "aws_iam_role_policy_attachment" "lambda_basic" {
  role       = aws_iam_role.lambda_exec_role.name
  policy_arn = "arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole"
}

resource "aws_iam_role_policy_attachment" "bedrock_full" {
  role       = aws_iam_role.lambda_exec_role.name
  policy_arn = "arn:aws:iam::aws:policy/AmazonBedrockFullAccess"
}

# Outputs
output "s3_bucket_name" {
  value = aws_s3_bucket.transcript_bucket.id
}

output "ingest_sqs_url" {
  value = aws_sqs_queue.ingest_queue.id
}
```

---

## 6. Public Exposure & Domain Binding

To make your YouTube Chatbot publicly accessible to users worldwide:

1. **Launch EC2 Instance**:
   - Ubuntu 22.04 LTS on `t2.micro` (Free Tier).
   - Inbound Security Group rules: Allow HTTP (`80`), HTTPS (`443`), and Custom TCP (`8501`).

2. **Deploy Streamlit Service**:
   ```bash
   sudo apt update && sudo apt install -y python3-pip git
   git clone https://github.com/your-username/youtube-rag-aws.git
   cd youtube-rag-aws/aws_deployment/frontend
   pip install -r requirements.txt
   nohup streamlit run app.py --server.port 8501 --server.address 0.0.0.0 &
   ```

3. **Bind Custom Domain & Nginx Reverse Proxy (Optional)**:
   - Install Nginx & Certbot for SSL (`https://yourdomain.com`).
   - Route traffic from port `80/443` to port `8501`.

---

## 7. YouTube Video Script & Recording Blueprint

Use this structured timeline to record your video **"Build & Deploy YouTube Chatbot RAG on AWS"**:

| Timestamp | Video Section | Screen / Visual Focus | Key Script Points & Callouts |
| :--- | :--- | :--- | :--- |
| `00:00 - 01:30` | **Hook & Demo** | Live demo of Streamlit Web App chatting with Demis Hassabis YouTube video. | *"In this video, we're building an asynchronous, production-ready YouTube RAG chatbot on AWS using S3, SQS, Lambda, Bedrock, and OpenSearch!"* |
| `01:30 - 04:00` | **Architecture Deep Dive** | Architectural diagram overlay (S3 ──► SQS ──► Lambda ──► OpenSearch ──► Bedrock). | Explain why asynchronous processing with SQS handles large video transcripts gracefully without request timeouts. |
| `04:00 - 06:30` | **AWS Free Tier vs Pricing** | Cost breakdown slide / table. | Explain OpenSearch cost vs $0 Pinecone/Gemini alternative so viewers can follow along completely free! |
| `06:30 - 10:00` | **Terraform Infrastructure** | VS Code editing `main.tf` and running `terraform apply`. | Provision S3, SQS, IAM roles, and API Gateway automatically. |
| `10:00 - 15:00` | **Lambda Code Walkthrough** | VS Code showing `lambda_indexer.py` & `lambda_retriever.py`. | Explain Titan Embeddings (`amazon.titan-embed-text-v1`) and Claude 3 Haiku / Titan LLM generation. |
| `15:00 - 18:30` | **Streamlit UI & Public Deploy** | EC2 terminal & browser output at `http://EC2-PUBLIC-IP:8501`. | Ingest transcript live, watch SQS message get processed, and ask questions! |
| `18:30 - 20:00` | **Outro & Github Code Link** | Outro screen with repository link. | Call to action: Like, Subscribe, Star the GitHub repo! |

---
*Playbook maintained by Adarsh Chaudhary — [rag_notebooks](https://github.com/AdarshChaudhary03/rag_notebooks)*
