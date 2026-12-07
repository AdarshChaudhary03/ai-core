import streamlit as st
import requests
import boto3
import json
from youtube_transcript_api import YouTubeTranscriptApi
from langchain_text_splitters import RecursiveCharacterTextSplitter

st.set_page_config(page_title="🎥 AWS YouTube Chatbot RAG", layout="wide", page_icon="🤖")

st.title("🎥 YouTube Video Chatbot (AWS RAG Pipeline)")
st.markdown("""
Welcome! This application lets you chat with any YouTube video by leveraging an event-driven AWS RAG pipeline:
**S3 ──► SQS ──► Lambda Indexer ──► OpenSearch Vector DB ──► API Gateway + Bedrock LLM**.
""")

# Sidebar settings
st.sidebar.header("⚙️ AWS Configuration")
api_gateway_url = st.sidebar.text_input("API Gateway Endpoint URL", value="https://xyz123.execute-api.us-east-1.amazonaws.com/query")
s3_bucket = st.sidebar.text_input("S3 Bucket Name", value="youtube-rag-transcripts-demo")

# Input section
st.subheader("1. Ingest YouTube Video")
video_url = st.text_input("Enter YouTube Video URL or Video ID:", value="https://www.youtube.com/watch?v=yLq5XCGyH9c")

def extract_video_id(url: str) -> str:
    if "v=" in url:
        return url.split("v=")[1].split("&")[0]
    elif "youtu.be/" in url:
        return url.split("youtu.be/")[1].split("?")[0]
    return url

video_id = extract_video_id(video_url)

col1, col2 = st.columns([1, 1])

with col1:
    if st.button("📥 Fetch & Ingest Transcript to AWS S3"):
        if not s3_bucket:
            st.error("Please specify a valid S3 Bucket Name in the sidebar!")
        else:
            with st.spinner("Fetching transcript & uploading payload..."):
                try:
                    transcript_list = YouTubeTranscriptApi().get_transcript(video_id, languages=['en', 'hi'])
                    full_text = " ".join([item['text'] for item in transcript_list])
                    
                    # Split transcript into chunks
                    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
                    chunks = [doc.page_content for doc in splitter.create_documents([full_text])]
                    
                    # Upload payload to S3 bucket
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
                    st.error(f"Failed to ingest video transcript: {e}")

with col2:
    if video_id:
        st.video(f"https://www.youtube.com/watch?v={video_id}")

st.divider()
st.subheader("💬 Chat with Video Context")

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
                    data = res.json()
                    answer = data.get("answer", "No answer returned.")
                    st.write(answer)
                    st.session_state.messages.append({"role": "assistant", "content": answer})
                    
                    if data.get("sources"):
                        with st.expander("🔍 View Retrieved Context Chunks"):
                            for idx, src in enumerate(data["sources"], 1):
                                st.markdown(f"**Chunk {idx}:** {src}")
                else:
                    st.error(f"API Gateway Error ({res.status_code}): {res.text}")
            except Exception as e:
                st.error(f"Failed to connect to API Gateway: {e}")
