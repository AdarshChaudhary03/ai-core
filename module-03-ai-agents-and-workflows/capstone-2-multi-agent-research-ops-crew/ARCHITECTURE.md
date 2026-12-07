# Engineering Team - Architecture & Design Document

## System Architecture Overview

```
┌─────────────────────────────────────────────────────────────────────┐
│                         User Input                                   │
│                   (Requirements File)                                │
└────────────────────────────┬────────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────────┐
│                    ProjectOrchestrator                               │
│                    (main.py)                                         │
│  Coordinates all phases and manages overall flow                    │
└────────────────────────────┬────────────────────────────────────────┘
                             │
        ┌────────────────────┼────────────────────┐
        │                    │                    │
        ▼                    ▼                    ▼
┌──────────────┐    ┌──────────────┐    ┌──────────────┐
│   Agents     │    │   Tools      │    │   Services   │
│              │    │              │    │              │
│ - PM Agent   │    │Code Generator│    │   Vector     │
│ - Tech Lead  │    │FileSystem    │    │   Store      │
│ - Backend    │    │Documentation│    │              │
│ - Frontend   │    │Analysis      │    │Context/Memory│
│ - QA         │    │              │    │              │
└──────────────┘    └──────────────┘    └──────────────┘
        │
        └──────────────────────┬──────────────────────┘
                               │
                               ▼
                    ┌──────────────────┐
                    │  Generated App   │
                    │                  │
                    │ - Backend Code   │
                    │ - Frontend Code  │
                    │ - Database       │
                    │ - Documentation  │
                    │ - Tests          │
                    └──────────────────┘
```

## Data Flow

```
Requirements
    │
    ├─── Text Parsing & Entity Extraction
    │
    ├─── Context Manager
    │    └─ Short-term memory (recent interactions)
    │    └─ Long-term memory (decisions)
    │    └─ Shared context (global state)
    │
    ├─── Vector Store (RAG)
    │    └─ Search for relevant patterns
    │    └─ Retrieve best practices
    │
    ├─── Agent Processing
    │    ├─ PM: Analyze & structure
    │    ├─ Tech Lead: Design architecture
    │    ├─ Backend: Generate API code
    │    ├─ Frontend: Generate UI code
    │    └─ QA: Create test plans
    │
    └─── Code Generation
        ├─ Write files to filesystem
        ├─ Create directory structure
        └─ Generate documentation
```

## Module Dependencies

```
main.py
├── config.py (Configuration)
├── agents/team.py (Agent definitions)
│   └── crewai (LLM)
├── tools/code_tools.py (Code generation)
├── rag/vector_store.py (RAG system)
│   └── chromadb, langchain
├── memory/context_manager.py (Context management)
└── Generated outputs in filesystem
```

## Agent Responsibilities

### Product Manager Agent
- **Input**: Raw requirements text
- **Process**: Parse, extract entities, identify features
- **Output**: Structured requirements, feature list, entities
- **Temperature**: 0.3 (deterministic)
- **Context**: Stores analysis in shared context

### Technical Lead Agent
- **Input**: Structured requirements, entities
- **Process**: Design architecture, plan database schema, define API endpoints
- **Output**: Architecture design, database schema, API specifications
- **Temperature**: 0.4 (careful planning)
- **Context**: References PM analysis, uses RAG for patterns

### Backend Engineer Agent
- **Input**: Architecture design
- **Process**: Generate Node.js code, create models, implement routes
- **Output**: Server.js, package.json, route handlers, models
- **Temperature**: 0.6 (balanced code generation)
- **Context**: Uses architecture from Tech Lead

### Frontend Engineer Agent
- **Input**: Architecture design, API specifications
- **Process**: Generate React components, create pages, connect APIs
- **Output**: React components, service integration, styling
- **Temperature**: 0.7 (flexible UI code)
- **Context**: References API specs and design

### QA Engineer Agent
- **Input**: Complete application design
- **Process**: Create test plans, identify test cases, plan automation
- **Output**: Test plan document, test case specifications
- **Temperature**: 0.8 (creative test scenarios)
- **Context**: Considers all components

## Temperature Strategy

Temperature controls the creativity/determinism of the Ollama model:

- **0.0 - 0.3**: Highly deterministic, focused, repetitive responses
  - Use for: Requirements analysis, architecture decisions, data validation
  - Benefit: Consistency, accuracy, predictability
  
- **0.4 - 0.6**: Balanced, structured responses with some variation
  - Use for: Code generation, API design, database schema
  - Benefit: Good quality code with reasonable variation
  
- **0.7 - 0.9**: Creative, exploratory, diverse responses
  - Use for: UI design, documentation, testing edge cases
  - Benefit: Rich content, comprehensive coverage
  
- **1.0+**: Maximum randomness
  - Use for: Brainstorming, creative exploration
  - Avoid for: Production code generation

## Memory Management

### Short-Term Memory
- Stores recent agent interactions
- Limited by `max_memory_items` (default: 10)
- Cleared periodically
- Used for immediate context

### Long-Term Memory
- Persistent storage of important decisions
- Unlimited growth
- Used for project history
- Example: "We chose JWT for authentication"

### Shared Context
- Global state accessible to all agents
- Key-value pairs
- Examples:
  - `requirements_analysis`: Parsed requirements
  - `architecture`: System design
  - `tech_stack`: Technology decisions
  - `generated_code`: All generated code

## RAG Implementation

### Vector Store Details
- **Backend**: ChromaDB
- **Embeddings**: Ollama embeddings (nomic-embed-text)
- **Chunk Size**: 400 tokens
- **Chunk Overlap**: 50 tokens

### RAG Workflow
1. Documents loaded from `knowledge_base/`
2. Split into chunks
3. Embedded using Ollama
4. Stored in ChromaDB
5. Agents can query with semantic search
6. Results provide context for code generation

### Knowledge Base Structure
```
knowledge_base/
├── api_patterns.md      # REST API best practices
├── database_patterns.md # Database design patterns
├── react_patterns.md    # React component patterns
├── testing_patterns.md  # Testing best practices
└── architecture_patterns.md # Architecture decisions
```

## Code Generation Strategy

### Phase 1: Requirement Analysis
- Extract entities (users, products, orders, etc.)
- Identify features and endpoints
- Define success criteria
- Output: Structured analysis

### Phase 2: Architecture Design
- Design database schema
- Define API endpoints
- Plan component structure
- Output: Architecture document

### Phase 3: Backend Generation
- Generate Express server setup
- Create models for entities
- Generate route handlers
- Create middleware
- Output: server.js, models, routes

### Phase 4: Frontend Generation
- Create React component structure
- Generate page components
- Create API service integration
- Generate styling templates
- Output: React components, services

### Phase 5: File Creation
- Create directory structure
- Write all generated files
- Set up package.json
- Create configuration templates
- Output: Complete project structure

### Phase 6: Documentation
- Generate README.md
- Create API documentation
- Generate setup guide
- Create testing plan
- Output: Complete documentation

## Configuration Management

### Environment Variables
```python
# Ollama
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.2
OLLAMA_TEMPERATURE=0.7

# RAG
RAG_CHUNK_SIZE=400
RAG_CHUNK_OVERLAP=50

# Memory
MEMORY_MAX_ITEMS=10
MEMORY_CONTEXT_WINDOW=4000
```

### Configuration Classes
- `OllamaConfig`: LLM parameters
- `RAGConfig`: Vector store settings
- `MemoryConfig`: Context management
- `ProjectConfig`: Overall project settings

## Error Handling

### Connection Errors
- Ollama unreachable: Fall back to error message
- Vector store errors: Continue with warning
- File system errors: Log and skip

### Generation Errors
- Parse failures: Use default templates
- Code generation issues: Generate scaffold
- Missing context: Use generic implementations

## Performance Considerations

### Memory Usage
- Vector store can grow large
- Context window limited by config
- Chunk size affects embedding quality

### Speed Optimization
- Batch similar tasks
- Cache embeddings
- Limit context window
- Adjust chunk size

### Scalability
- Design for multiple projects
- Use separate directories
- Independent context per project
- Parallel agent execution possible

## Extension Points

### Add New Agent
1. Inherit from `Agent` class
2. Define role and backstory
3. Add to team
4. Create corresponding tasks

### Add New Tool
1. Create new method in tool class
2. Register in agent
3. Add to task workflows
4. Document output format

### Add RAG Knowledge
1. Create markdown files in `knowledge_base/`
2. Auto-indexed on startup
3. Available to all agents
4. Improves context quality

### Customize Temperature
1. Edit `config.py`
2. Different temps per agent
3. Adjust for your needs
4. Test and iterate

## Security Considerations

### LLM Security
- Model runs locally (no external calls to OpenAI)
- API is localhost-only (default)
- No data sent to external services

### Generated Code
- Basic structure provided
- Input validation needed
- SQL injection prevention recommended
- XSS protection in React

### File Operations
- Output directory configurable
- Existing files preserved
- No dangerous operations

## Testing Strategy

### Unit Tests
- Test individual tools
- Test context management
- Test code generation functions

### Integration Tests
- Test full orchestration flow
- Test agent interactions
- Test file creation

### Quality Checks
- Generated code syntax validation
- Architecture consistency checks
- Documentation completeness

## Deployment Considerations

### Generated App Deployment
- Standard Node.js deployment
- Environment configuration
- Database setup
- API testing before production

### System Requirements
- Python 3.9+
- Node.js 16+ (for generated apps)
- 8GB RAM (for Ollama + database)
- 20GB disk (for model + outputs)

---

This architecture enables a scalable, extensible multi-agent system that leverages local LLMs for sophisticated code generation and project planning.
