"""
Main Orchestration Script for Engineering Team Project
Coordinates all agents to build a functional application from requirements
"""
import os
import sys
import json
from datetime import datetime
from typing import Dict, Any, List

sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

from config import config
from agents.team import EngineeringTeam
from tools.code_tools import (
    CodeGenerationTool, FileSystemTool, DocumentationTool, AnalysisTool
)
from memory.context_manager import context_manager
from rag.vector_store import vector_store

class ProjectOrchestrator:
    """Orchestrates the entire project development process"""
    
    def __init__(self):
        """Initialize the orchestrator"""
        self.team = EngineeringTeam()
        self.analysis_tool = AnalysisTool()
        self.code_tool = CodeGenerationTool()
        self.file_tool = FileSystemTool()
        self.doc_tool = DocumentationTool()
        self.project_config = {}
        
        print("🚀 Engineering Team Multi-Agent System Initialized")
        print(f"📍 Ollama Model: {config.ollama.model}")
        print(f"🎯 Project Output: {config.output_dir}")
    
    def load_requirements(self, requirements_file: str) -> str:
        """Load requirements from file"""
        try:
            with open(requirements_file, 'r', encoding='utf-8') as f:
                return f.read()
        except FileNotFoundError:
            print(f"❌ Requirements file not found: {requirements_file}")
            return ""
    
    def phase_1_requirements_analysis(self, requirements: str) -> Dict[str, Any]:
        """Phase 1: Analyze requirements"""
        print("\n" + "="*60)
        print("📋 PHASE 1: Requirements Analysis")
        print("="*60)
        
        # Add to context
        context_manager.add_to_short_term("pm", f"Analyzing requirements: {requirements[:100]}...")
        
        # Parse requirements
        analysis = self.analysis_tool.parse_requirements(requirements)
        
        print(f"✅ Identified {len(analysis['entities'])} entities: {analysis['entities']}")
        print(f"✅ Identified {len(analysis['endpoints'])} endpoints: {analysis['endpoints']}")
        print(f"✅ Identified {len(analysis['features'])} features")
        
        # Save analysis
        context_manager.set_shared_context("requirements_analysis", analysis)
        
        return analysis
    
    def phase_2_architecture_design(self, analysis: Dict[str, Any]) -> Dict[str, Any]:
        """Phase 2: Design system architecture"""
        print("\n" + "="*60)
        print("🏗️  PHASE 2: System Architecture Design")
        print("="*60)
        
        context_manager.add_to_short_term("tech_lead", "Designing system architecture...")
        
        architecture = {
            "timing": datetime.now().isoformat(),
            "backend": self.code_tool.generate_nodejs_backend("app", ""),
            "frontend": self.code_tool.generate_react_frontend("app", ""),
            "database": self.code_tool.generate_database_schema("app", analysis.get("entities", [])),
            "entities": analysis.get("entities", []),
        }
        
        print("✅ Backend architecture designed (Node.js + Express)")
        print("✅ Frontend architecture designed (React + Tailwind)")
        print(f"✅ Database schema with entities: {analysis.get('entities', [])}")
        
        context_manager.set_shared_context("architecture", architecture)
        
        return architecture
    
    def phase_3_code_generation(self, app_name: str, architecture: Dict[str, Any]) -> Dict[str, str]:
        """Phase 3: Generate code"""
        print("\n" + "="*60)
        print("💻 PHASE 3: Code Generation")
        print("="*60)
        
        context_manager.add_to_short_term("backend", "Generating backend code...")
        context_manager.add_to_short_term("frontend", "Generating frontend code...")
        
        generated_code = {}
        
        # Generate package.json
        package_json = {
            "name": app_name,
            "version": "1.0.0",
            "description": "Generated application",
            "main": "src/index.js",
            "scripts": {
                "start": "node src/index.js",
                "dev": "nodemon src/index.js",
                "test": "jest"
            },
            "dependencies": {
                "express": "^4.18.0",
                "sqlite3": "^5.1.6",
                "cors": "^2.8.5",
                "dotenv": "^16.0.0"
            },
            "devDependencies": {
                "nodemon": "^2.0.20"
            }
        }
        generated_code["package.json"] = json.dumps(package_json, indent=2)
        
        # Generate main server file
        server_code = '''const express = require('express');
const cors = require('cors');
const sqlite3 = require('sqlite3').verbose();
require('dotenv').config();

const app = express();
const PORT = process.env.PORT || 3000;

// Middleware
app.use(cors());
app.use(express.json());

// Database setup
const db = new sqlite3.Database('./data.db', (err) => {
    if (err) console.error('Database connection error:', err);
    else console.log('Connected to SQLite database');
});

// Routes
app.get('/api/health', (req, res) => {
    res.json({ status: 'OK', timestamp: new Date().toISOString() });
});

// Start server
app.listen(PORT, () => {
    console.log(`Server running on http://localhost:${PORT}`);
});

module.exports = app;
'''
        generated_code["server.js"] = server_code
        
        # Generate React App.jsx
        react_code = '''import React, { useState, useEffect } from 'react';
import './App.css';

function App() {
    const [data, setData] = useState(null);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        fetch('http://localhost:3000/api/health')
            .then(res => res.json())
            .then(data => {
                setData(data);
                setLoading(false);
            })
            .catch(err => {
                console.error('Error:', err);
                setLoading(false);
            });
    }, []);

    return (
        <div className="App">
            <h1>Engineering Team Generated App</h1>
            {loading ? <p>Loading...</p> : <p>Status: {data?.status}</p>}
        </div>
    );
}

export default App;
'''
        generated_code["App.jsx"] = react_code
        
        print("✅ Generated package.json")
        print("✅ Generated server.js")
        print("✅ Generated React App.jsx")
        
        context_manager.set_shared_context("generated_code", generated_code)
        
        return generated_code
    
    def phase_4_create_project_structure(self, app_name: str, generated_code: Dict[str, str]) -> str:
        """Phase 4: Create actual project files"""
        print("\n" + "="*60)
        print("📁 PHASE 4: Creating Project Structure")
        print("="*60)
        
        # Create project directory
        project_dir = os.path.join(config.output_dir, app_name)
        
        # Create directory structure
        structure = {
            "src": {
                "routes": {},
                "controllers": {},
                "models": {},
                "middleware": {},
                "utils": {}
            },
            "public": {},
            "tests": {},
            "data": {},
            "docs": {}
        }
        
        self.file_tool.create_project_structure(project_dir, structure)
        
        # Save generated files
        for filename, content in generated_code.items():
            if filename == "package.json":
                filepath = os.path.join(project_dir, filename)
            elif filename == "server.js":
                filepath = os.path.join(project_dir, "src", filename)
            elif filename == "App.jsx":
                filepath = os.path.join(project_dir, "src", filename)
            else:
                filepath = os.path.join(project_dir, filename)
            
            self.file_tool.save_to_file(filepath, content)
        
        print(f"✅ Created project directory: {project_dir}")
        print(f"✅ Generated {len(generated_code)} code files")
        
        return project_dir
    
    def phase_5_generate_documentation(self, app_name: str, analysis: Dict[str, Any], project_dir: str) -> None:
        """Phase 5: Generate documentation"""
        print("\n" + "="*60)
        print("📚 PHASE 5: Documentation Generation")
        print("="*60)
        
        # Generate README
        features = [
            "RESTful API with Node.js and Express",
            "SQLite database",
            "React frontend with Tailwind CSS",
            "CORS enabled for cross-origin requests"
        ]
        readme = self.doc_tool.generate_readme(app_name, "Auto-generated application", features)
        
        # Generate API docs
        endpoints = [
            {"method": "GET", "path": "/api/health", "description": "Health check endpoint"}
        ]
        api_docs = self.doc_tool.generate_api_docs(endpoints)
        
        # Save documentation
        self.file_tool.save_to_file(os.path.join(project_dir, "README.md"), readme)
        self.file_tool.save_to_file(os.path.join(project_dir, "docs", "API.md"), api_docs)
        
        # Generate setup guide
        setup_guide = f"""# Setup Guide for {app_name}

## Prerequisites
- Node.js v16+
- npm v8+

## Installation

1. Navigate to the project directory:
\\`\\`\\`bash
cd {project_dir}
\\`\\`\\`

2. Install dependencies:
\\`\\`\\`bash
npm install
\\`\\`\\`

3. Create .env file:
\\`\\`\\`bash
cp .env.example .env
\\`\\`\\`

4. Start the development server:
\\`\\`\\`bash
npm run dev
\\`\\`\\`

The application will be available at http://localhost:3000

## API Endpoints
- GET /api/health - Health check endpoint

## Database
SQLite database file: ./data.db
Automatically created on first run.

## Environment Variables
- PORT: Server port (default: 3000)
- NODE_ENV: Environment (development/production)
"""
        self.file_tool.save_to_file(os.path.join(project_dir, "docs", "SETUP.md"), setup_guide)
        
        print("✅ Generated README.md")
        print("✅ Generated API documentation")
        print("✅ Generated setup guide")
    
    def phase_6_testing_plan(self, project_dir: str) -> None:
        """Phase 6: Generate testing plan"""
        print("\n" + "="*60)
        print("🧪 PHASE 6: Testing Plan Generation")
        print("="*60)
        
        test_plan = """# Testing Plan

## Unit Tests
- Test individual functions and modules
- Use Jest framework
- Aim for 80% code coverage

## Integration Tests
- Test API endpoints
- Test database operations
- Test frontend-backend communication

## End-to-End Tests
- Test complete user workflows
- Test authentication flows (if applicable)
- Test data persistence

## Test Cases
1. API Health Check
   - Route: GET /api/health
   - Expected: { status: 'OK' }

2. Database Connection
   - Expected: Successfully connects to SQLite

3. Frontend Rendering
   - Expected: React app loads without errors
"""
        
        self.file_tool.save_to_file(os.path.join(project_dir, "docs", "TESTING.md"), test_plan)
        
        print("✅ Generated testing plan")
    
    def run_complete_pipeline(self, requirements_file: str, app_name: str) -> Dict[str, Any]:
        """Run the complete development pipeline"""
        print("\n" + "🚀 "*20)
        print("ENGINEERING TEAM - COMPLETE DEVELOPMENT PIPELINE")
        print("🚀 "*20)
        
        # Load requirements
        requirements = self.load_requirements(requirements_file)
        if not requirements:
            print("❌ Could not load requirements")
            return {}
        
        # Run all phases
        analysis = self.phase_1_requirements_analysis(requirements)
        architecture = self.phase_2_architecture_design(analysis)
        generated_code = self.phase_3_code_generation(app_name, architecture)
        project_dir = self.phase_4_create_project_structure(app_name, generated_code)
        self.phase_5_generate_documentation(app_name, analysis, project_dir)
        self.phase_6_testing_plan(project_dir)
        
        # Final summary
        print("\n" + "="*60)
        print("✨ PROJECT GENERATION COMPLETE!")
        print("="*60)
        print(f"📦 Project Location: {project_dir}")
        print(f"📋 Documentation: {os.path.join(project_dir, 'docs')}")
        print(f"📊 Memory Summary: {context_manager.get_memory_summary()}")
        
        return {
            "project_path": project_dir,
            "analysis": analysis,
            "architecture": architecture,
            "generated_files": len(generated_code),
            "timestamp": datetime.now().isoformat()
        }

if __name__ == "__main__":
    # Example usage
    orchestrator = ProjectOrchestrator()
    
    # Check if requirements file is provided
    if len(sys.argv) > 1:
        requirements_file = sys.argv[1]
        app_name = sys.argv[2] if len(sys.argv) > 2 else "generated_app"
    else:
        print("\nUsage: python main.py <requirements_file> [app_name]")
        print("Example: python main.py requirements.txt my_app")
        requirements_file = "requirements.txt"
        app_name = "generated_app"
    
    result = orchestrator.run_complete_pipeline(requirements_file, app_name)
