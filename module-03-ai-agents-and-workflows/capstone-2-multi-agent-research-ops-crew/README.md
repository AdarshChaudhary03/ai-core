# Engineering Team Multi-Agent Project - README

## 🎯 Project Overview

This is an advanced multi-agent system that automatically generates full-stack web applications from natural language requirements. It combines multiple cutting-edge technologies:

- **CrewAI**: Multi-agent orchestration framework
- **Ollama**: Local LLM capabilities (llama3.2)
- **RAG**: Retrieval Augmented Generation for knowledge context
- **LangChain**: LLM framework for advanced capabilities
- **Memory & Context Management**: Shared context across agents
- **Code Generation**: Automated frontend and backend generation

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────┐
│          Requirements (Natural Language)             │
└────────────────────┬────────────────────────────────┘
                     │
          ┌──────────▼──────────┐
          │    Requirements     │
          │     Analysis        │
          │   (PM Agent)        │
          └──────────┬──────────┘
                     │
          ┌──────────▼──────────┐
          │    Architecture     │
          │     Design          │
          │ (Tech Lead Agent)   │
          └──────────┬──────────┘
                     │
          ┌──────────▼──────────┐
          │  Code Generation    │
          │ (BE & FE Agents)    │
          └──────────┬──────────┘
                     │
          ┌──────────▼──────────┐
          │ Project Structure   │
          │   & Files Creation  │
          └──────────┬──────────┘
                     │
          ┌──────────▼──────────┐
          │  Documentation      │
          │   Generation        │
          └──────────┬──────────┘
                     │
          ┌──────────▼──────────┐
          │   Testing Plan      │
          │  (QA Agent)         │
          └──────────┬──────────┘
                     │
          ┌──────────▼──────────┐
          │  Functional App     │
          │  (Node.js + React)  │
          └─────────────────────┘
```

## 🤖 Agent Roles

### 1. **Product Manager Agent**
- Analyzes requirements
- Identifies key features and entities
- Defines success criteria
- Creates feature specifications

### 2. **Technical Lead Agent**
- Designs system architecture
- Creates database schemas
- Plans API endpoints
- Ensures scalability

### 3. **Backend Engineer Agent**
- Generates Node.js/Express server code
- Creates database models
- Implements API routes
- Sets up middleware

### 4. **Frontend Engineer Agent**
- Generates React components
- Creates page layouts
- Implements API integration
- Styles UI with Tailwind CSS

### 5. **QA Engineer Agent**
- Creates test plans
- Defines test cases
- Identifies edge cases
- Plans test automation

## 🚀 Quick Start

### Prerequisites
```bash
# Install dependencies
pip install -r requirements.txt

# Ensure Ollama is running
ollama serve  # Run in separate terminal
ollama pull llama3.2  # If not already pulled
```

### Basic Usage

1. **Create a requirements file** (`requirements.txt` file in project folder):
```
A simple TODO application where users can:
- Create tasks with title and description
- Mark tasks as complete
- Delete tasks
- Filter tasks by status
```

2. **Run the orchestrator**:
```bash
cd engineering_team
python main.py ../requirements.txt my_todo_app
```

3. **Find your generated app**:
```
generated_apps/my_todo_app/
```

## 📂 Project Structure

```
week-8-major-project/
├── engineering_team/
│   ├── main.py                 # Main orchestration script
│   ├── config.py               # Configuration management
│   ├── agents/
│   │   └── team.py            # Agent definitions
│   ├── tools/
│   │   └── code_tools.py       # Code generation tools
│   ├── rag/
│   │   └── vector_store.py     # RAG implementation
│   ├── memory/
│   │   └── context_manager.py  # Context & memory management
│   ├── knowledge_base/         # Documents for RAG
│   ├── generated_apps/         # Output directory
│   └── chroma_db/             # Vector store data
├── requirements.txt
├── REQUIREMENTS_EXAMPLES.md    # Example requirements
└── README.md
```

## 🔧 Configuration

Edit `engineering_team/config.py` to customize:

```python
# Ollama Settings
OllamaConfig:
    base_url = "http://localhost:11434"
    model = "llama3.2"
    temperature = 0.7  # Lower = more deterministic, Higher = more creative

# RAG Settings
RAGConfig:
    embedding_model = "nomic-embed-text"
    chunk_size = 400
    chunk_overlap = 50

# Memory Settings
MemoryConfig:
    context_window = 4000
    memory_type = "short_term|long_term|hybrid"
    max_memory_items = 10
```

## 🧠 Key Features

### 1. Multi-Agent Orchestration
Each agent specializes in their domain and collaborates through a shared context system.

### 2. RAG Integration
The system uses Retrieval Augmented Generation to:
- Reference best practices from knowledge base
- Provide context for code generation
- Ensure consistency across the project

### 3. Memory & Context Management
- **Short-term memory**: Recent interactions between agents
- **Long-term memory**: Important decisions and patterns
- **Shared context**: Global project state accessible to all agents

### 4. Adaptive Temperature
- **Requirements analysis & planning**: Lower temperature (deterministic)
- **Code generation**: Medium temperature (balanced)
- **Documentation**: Higher temperature (creative)

### 5. Automatic Code Generation
Generates:
- Node.js Express backend with proper structure
- SQLite database schemas
- React components and pages
- API service integration
- Environment configurations

## 📊 Output Structure

Generated applications include:

```
generated_apps/my_app/
├── src/
│   ├── routes/          # API route definitions
│   ├── controllers/      # Business logic
│   ├── models/          # Database models
│   ├── middleware/      # Express middleware
│   └── utils/           # Utility functions
├── public/              # Static assets
├── tests/               # Test files
├── data/                # Database files
├── docs/
│   ├── README.md        # Project overview
│   ├── API.md           # API documentation
│   ├── SETUP.md         # Setup instructions
│   └── TESTING.md       # Testing plan
├── package.json         # Dependencies
└── .env.example         # Environment template
```

## 🔄 Development Workflow

1. **Define Requirements**: Write clear requirements in natural language
2. **Run Orchestrator**: Execute the main script
3. **Review Generated Code**: Check the generated structure
4. **Customize**: Add business logic and database queries
5. **Deploy**: Use standard Node.js deployment methods

## 📚 Knowledge Base

Add custom knowledge to enhance code generation:

```bash
# Add documents to knowledge_base/
echo "Best practices for REST APIs..." > knowledge_base/api_patterns.md
```

The RAG system will automatically index these for context.

## 🧪 Example Usage

### Example 1: Simple TODO App
```bash
python main.py requirements/todo.txt todo_app
```

### Example 2: E-Commerce Platform
```bash
python main.py requirements/ecommerce.txt shop_app
```

### Example 3: Content Management System
```bash
python main.py requirements/cms.txt cms_app
```

See `REQUIREMENTS_EXAMPLES.md` for detailed requirements templates.

## 🛠️ Extending the System

### Add New Agent
```python
def _create_devops_agent(self) -> Agent:
    return Agent(
        role="DevOps Engineer",
        goal="Deploy and manage infrastructure",
        backstory="...",
        llm=ollama_llm,
        verbose=True,
    )
```

### Add New Tool
```python
class DeploymentTool:
    @staticmethod
    def generate_dockerfile(app_name: str) -> str:
        # Generate Docker configuration
        pass
```

### Customize Agent Behavior
Edit temperature and other parameters in `config.py` for different agent behaviors.

## 📈 Performance Tips

1. **Optimize chunk size**: Adjust `RAG.chunk_size` based on your requirements
2. **Manage context window**: Set `MemoryConfig.context_window` based on available memory
3. **Batch processing**: Generate multiple apps in sequence to warm up the model
4. **Monitor memory**: Check `context_manager.get_memory_summary()` regularly

## 🐛 Troubleshooting

### Ollama Connection Issues
```bash
# Check if Ollama is running
curl http://localhost:11434/api/tags

# Restart Ollama
ollama serve
```

### Vector Store Issues
```bash
# Reset vector store
rm -rf engineering_team/chroma_db
# Will be recreated on next run
```

### Memory Issues
Reduce `max_memory_items` or `context_window` in `config.py`

## 📖 Learning Resources

- **CrewAI**: https://github.com/joaomdmoura/crewai
- **Ollama**: https://ollama.ai
- **LangChain**: https://langchain.com
- **RAG Patterns**: https://docs.langchain.com/docs/use_cases/question_answering

## 🎓 Advanced Features

### Custom Memory Strategies
Implement custom memory classes inheriting from `ContextManager`

### MCP Server Integration
Connect external tools via Model Context Protocol

### HuggingFace Integration
Use HuggingFace models for embeddings and specialized tasks

### Advanced RAG
Implement multi-hop reasoning, metadata filtering, and semantic chunking

## 📝 License

This project is part of the GenAI Summer Internship Curriculum.

## 🤝 Contributing

Add new agents, tools, and knowledge to improve the system!

---

**Happy Building! 🚀**
