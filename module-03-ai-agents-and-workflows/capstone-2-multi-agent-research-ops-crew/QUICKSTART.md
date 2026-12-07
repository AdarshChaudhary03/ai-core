# Quick Start Guide

## ⚡ 5-Minute Setup

### Step 1: Install Dependencies
```bash
cd /Users/adarshchaudhary/Desktop/ai-projects/codexai/week-8-major-project
pip install -r requirements.txt
```

### Step 2: Ensure Ollama is Running
```bash
# In a new terminal
ollama serve

# In another terminal, pull the model (if not already done)
ollama pull llama3.2

# Test the connection
curl http://localhost:11434/api/tags
```

### Step 3: Create a Requirements File
Create `my_requirements.txt`:
```
A simple note-taking application where users can:
- Create, read, update, and delete notes
- Search notes by keyword
- Organize notes with tags
- Mark notes as favorite
- Dark mode support
```

### Step 4: Run the Orchestrator
```bash
cd engineering_team
python main.py ../my_requirements.txt notes_app
```

### Step 5: Check Generated Application
```bash
cd generated_apps/notes_app
ls -la
# You'll see:
# - package.json (dependencies)
# - src/ (source code)
# - docs/ (documentation)
# - README.md (project overview)
```

## 🎯 What Gets Generated?

✅ Complete Node.js backend with Express
✅ React frontend components
✅ SQLite database schema
✅ RESTful API structure
✅ Environment configuration
✅ Documentation (README, API docs, setup guide)
✅ Testing plan
✅ All ready to run!

## 🚀 Run Generated App

```bash
cd generated_apps/notes_app

# Install dependencies
npm install

# Create environment file
cp .env.example .env

# Run development server
npm run dev

# Backend runs on: http://localhost:3000
# Database: ./data.db
```

## 📚 More Examples

See `REQUIREMENTS_EXAMPLES.md` for:
- TODO Application Template
- E-Commerce Platform Template
- CMS Blog Template
- Detailed requirements for each

## 🔧 Customization

### Change Model
Edit `engineering_team/config.py`:
```python
class OllamaConfig(BaseModel):
    model: str = "mistral"  # or "neural-chat", etc.
```

### Change Temperature
```python
class OllamaConfig(BaseModel):
    temperature: float = 0.5  # Lower = deterministic, Higher = creative
```

### Add Custom Knowledge
```bash
cp your_document.md engineering_team/knowledge_base/
# It will be automatically indexed by RAG
```

## ✨ Advanced Features

### 1. Use Different Ollama Models
```python
# In config.py
model: str = "mistral"  # or "neural-chat", "dolphin-mixtral"
```

### 2. Enable RAG Knowledge Base
```bash
# Add docs to knowledge base
echo "REST API Best Practices..." > engineering_team/knowledge_base/api_patterns.md
# Auto-indexed on next run
```

### 3. Monitor Agent Context
```python
# In main.py
from memory.context_manager import context_manager
print(context_manager.get_memory_summary())
# See what agents remember
```

### 4. Track Project Decisions
```python
# Shared across all agents
context_manager.set_shared_context("tech_stack", "Node.js + React")
context_manager.get_shared_context("tech_stack")
```

## 📊 Architecture Summary

```
Requirements
    ↓
PM Agent (Analyze)
    ↓
Tech Lead Agent (Design)
    ↓
Backend Agent (Code Backend)
    ↓
Frontend Agent (Code Frontend)
    ↓
Documentation Agent (Create Docs)
    ↓
QA Agent (Testing Plan)
    ↓
Complete Functional App ✨
```

## 🆘 Troubleshooting

### "Connection refused" for Ollama
```bash
# Check if Ollama is running
ps aux | grep ollama

# Start Ollama
ollama serve

# Test connection
curl http://localhost:11434/api/tags
```

### "Module not found" errors
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall

# Check Python version (3.9+)
python --version
```

### "No space left on device" for vector store
```bash
# Clear vector store
rm -rf engineering_team/chroma_db/*
# Will be recreated on next run
```

## 📖 Next Steps

1. Try the 3 example requirements
2. Create your own requirements
3. Customize generated code as needed
4. Deploy using standard Node.js methods
5. Extend with MCP servers or HuggingFace models

---

**Happy Building! 🚀**

For detailed documentation, see `README.md`
