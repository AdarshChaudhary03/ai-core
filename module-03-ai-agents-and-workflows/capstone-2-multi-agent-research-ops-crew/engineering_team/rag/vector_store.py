"""
RAG Vector Store Implementation using ChromaDB
"""
import os
from typing import List, Dict, Any
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from config import config

class VectorStore:
    """Vector store for RAG implementation"""
    
    def __init__(self):
        """Initialize vector store with Ollama embeddings"""
        self.embeddings = OllamaEmbeddings(
            base_url=config.ollama.base_url,
            model=config.ollama.model
        )
        
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=config.rag.chunk_size,
            chunk_overlap=config.rag.chunk_overlap
        )
        
        self.vector_store = Chroma(
            collection_name="engineering_knowledge",
            embedding_function=self.embeddings,
            persist_directory=config.rag.vector_db_path
        )
    
    def add_documents(self, documents: List[Dict[str, Any]]) -> None:
        """Add documents to vector store"""
        docs_to_add = []
        for doc in documents:
            chunks = self.text_splitter.split_text(doc.get("content", ""))
            for chunk in chunks:
                docs_to_add.append(Document(
                    page_content=chunk,
                    metadata={"source": doc.get("name", "unknown")}
                ))
        
        if docs_to_add:
            self.vector_store.add_documents(docs_to_add)
            self.vector_store.persist()
    
    def search(self, query: str, k: int = 5) -> List[Dict[str, Any]]:
        """Search for relevant documents"""
        results = self.vector_store.similarity_search(query, k=k)
        return [
            {
                "content": doc.page_content,
                "source": doc.metadata.get("source", "unknown")
            }
            for doc in results
        ]
    
    def add_knowledge_files(self, directory: str) -> None:
        """Load and index all knowledge files from a directory"""
        documents = []
        for filename in os.listdir(directory):
            if filename.endswith(('.txt', '.md', '.py')):
                filepath = os.path.join(directory, filename)
                try:
                    with open(filepath, 'r', encoding='utf-8') as f:
                        content = f.read()
                        documents.append({
                            "name": filename,
                            "content": content
                        })
                except Exception as e:
                    print(f"Error reading {filename}: {e}")
        
        if documents:
            self.add_documents(documents)
            print(f"Added {len(documents)} documents to vector store")

# Global vector store instance
vector_store = VectorStore()
