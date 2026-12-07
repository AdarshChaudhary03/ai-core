"""
Configuration for the Engineering Team Project
"""
from pydantic import BaseModel
from typing import Optional
import os
from dotenv import load_dotenv

load_dotenv()

class OllamaConfig(BaseModel):
    """Ollama configuration"""
    base_url: str = "http://localhost:11434"
    model: str = "llama3.2"
    temperature: float = 0.7
    top_p: float = 1.0
    top_k: int = 40

class RAGConfig(BaseModel):
    """RAG configuration"""
    embedding_model: str = "nomic-embed-text"
    chunk_size: int = 400
    chunk_overlap: int = 50
    vector_db_path: str = "./chroma_db"

class MemoryConfig(BaseModel):
    """Memory and context configuration"""
    context_window: int = 4000
    memory_type: str = "short_term"  # short_term, long_term, hybrid
    max_memory_items: int = 10

class ProjectConfig(BaseModel):
    """Main project configuration"""
    ollama: OllamaConfig = OllamaConfig()
    rag: RAGConfig = RAGConfig()
    memory: MemoryConfig = MemoryConfig()
    project_name: str = "Engineering Team Multi-Agent System"
    output_dir: str = "./generated_apps"
    knowledge_base_dir: str = "./knowledge_base"

# Load configuration
config = ProjectConfig()

# Create necessary directories
os.makedirs(config.output_dir, exist_ok=True)
os.makedirs("./memory", exist_ok=True)
os.makedirs(config.rag.vector_db_path, exist_ok=True)
