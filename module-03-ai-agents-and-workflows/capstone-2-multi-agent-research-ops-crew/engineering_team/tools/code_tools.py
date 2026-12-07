"""
Tools for the Engineering Team Agents
"""
from typing import Dict, Any, List
import os
import json
from datetime import datetime

class CodeGenerationTool:
    """Tool for generating code"""
    
    @staticmethod
    def generate_nodejs_backend(app_name: str, requirements: str) -> Dict[str, Any]:
        """Generate Node.js backend structure"""
        return {
            "type": "nodejs_backend",
            "structure": {
                "src": {
                    "routes": "Endpoint definitions",
                    "controllers": "Business logic",
                    "models": "Database models",
                    "middleware": "Express middleware",
                    "utils": "Utility functions"
                },
                "db": "Database initialization",
                "tests": "Test files",
                "package.json": "Dependencies and scripts",
                ".env.example": "Environment variables"
            },
            "dependencies": {
                "express": "Web framework",
                "sqlite3": "Local database",
                "cors": "Cross-origin requests",
                "dotenv": "Environment variables",
                "nodemon": "Development server"
            }
        }
    
    @staticmethod
    def generate_react_frontend(app_name: str, requirements: str) -> Dict[str, Any]:
        """Generate React frontend structure"""
        return {
            "type": "react_frontend",
            "structure": {
                "src": {
                    "components": "Reusable components",
                    "pages": "Page components",
                    "services": "API services",
                    "hooks": "Custom React hooks",
                    "styles": "CSS/styling"
                },
                "public": "Static assets",
                "package.json": "Dependencies",
                ".env": "Environment variables"
            },
            "dependencies": {
                "react": "UI library",
                "react-router-dom": "Routing",
                "axios": "HTTP client",
                "tailwindcss": "Styling"
            }
        }
    
    @staticmethod
    def generate_database_schema(app_name: str, entities: List[str]) -> str:
        """Generate database schema"""
        schema = "-- SQLite Database Schema\n\n"
        for entity in entities:
            schema += f"CREATE TABLE {entity.lower()}s (\n"
            schema += f"    id INTEGER PRIMARY KEY AUTOINCREMENT,\n"
            schema += f"    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,\n"
            schema += f"    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP\n"
            schema += ");\n\n"
        return schema

class FileSystemTool:
    """Tool for file system operations"""
    
    @staticmethod
    def create_project_structure(base_path: str, structure: Dict[str, Any]) -> bool:
        """Create project directory structure"""
        try:
            def create_dirs(path: str, struct: Any):
                if isinstance(struct, dict):
                    for key, value in struct.items():
                        new_path = os.path.join(path, key)
                        os.makedirs(new_path, exist_ok=True)
                        if isinstance(value, dict):
                            create_dirs(new_path, value)
                        elif isinstance(value, str):
                            # Create placeholder files
                            with open(os.path.join(new_path, ".placeholder"), 'w') as f:
                                f.write(f"# {value}")
            
            os.makedirs(base_path, exist_ok=True)
            create_dirs(base_path, structure)
            return True
        except Exception as e:
            print(f"Error creating project structure: {e}")
            return False
    
    @staticmethod
    def save_to_file(filepath: str, content: str) -> bool:
        """Save content to file"""
        try:
            os.makedirs(os.path.dirname(filepath), exist_ok=True)
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            return True
        except Exception as e:
            print(f"Error saving file {filepath}: {e}")
            return False

class DocumentationTool:
    """Tool for generating documentation"""
    
    @staticmethod
    def generate_readme(app_name: str, description: str, features: List[str]) -> str:
        """Generate README.md"""
        readme = f"# {app_name}\n\n"
        readme += f"## Description\n{description}\n\n"
        readme += "## Features\n"
        for feature in features:
            readme += f"- {feature}\n"
        readme += "\n## Installation\n"
        readme += "```bash\nnpm install\n```\n\n"
        readme += "## Running the Application\n"
        readme += "```bash\nnpm start\n```\n\n"
        readme += "## API Documentation\n"
        readme += "See API.md for detailed endpoint documentation.\n"
        return readme
    
    @staticmethod
    def generate_api_docs(endpoints: List[Dict[str, str]]) -> str:
        """Generate API documentation"""
        docs = "# API Documentation\n\n"
        for endpoint in endpoints:
            docs += f"## {endpoint.get('method', 'GET')} {endpoint.get('path', '/')}\n"
            docs += f"Description: {endpoint.get('description', 'N/A')}\n\n"
        return docs

class AnalysisTool:
    """Tool for analyzing requirements"""
    
    @staticmethod
    def parse_requirements(requirements_text: str) -> Dict[str, Any]:
        """Parse requirements into structured format"""
        analysis = {
            "entities": [],
            "endpoints": [],
            "features": [],
            "technologies": ["Node.js", "React", "SQLite"],
            "extracted_at": datetime.now().isoformat()
        }
        
        # Simple parsing logic
        lines = requirements_text.split('\n')
        for line in lines:
            line = line.strip().lower()
            if 'user' in line or 'product' in line or 'order' in line:
                analysis["entities"].extend(['user', 'product', 'order'])
            if 'api' in line or 'endpoint' in line:
                analysis["endpoints"].append(line)
            if 'feature' in line or 'should' in line:
                analysis["features"].append(line)
        
        # Remove duplicates
        analysis["entities"] = list(set(analysis["entities"]))
        analysis["endpoints"] = list(set(analysis["endpoints"]))
        analysis["features"] = list(set(analysis["features"]))
        
        return analysis
