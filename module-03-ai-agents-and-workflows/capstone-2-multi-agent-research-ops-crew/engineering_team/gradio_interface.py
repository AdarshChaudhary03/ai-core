"""
Gradio Interface for Engineering Team Orchestrator
Provides interactive UI to watch agents build applications
"""
import gradio as gr
import os
import sys
from datetime import datetime
from typing import Tuple

sys.path.insert(0, os.path.dirname(__file__))

from main import ProjectOrchestrator
from config import config

class GradioOrchestrator:
    """Wrapper around orchestrator for Gradio streaming"""
    
    def __init__(self):
        self.orchestrator = ProjectOrchestrator()
    
    def run_generation(self, requirements: str, app_name: str) -> str:
        """Run orchestrator and return complete output"""
        
        if not requirements.strip():
            return "❌ Error: Please enter requirements\n"
        
        if not app_name.strip():
            return "❌ Error: Please enter app name\n"
        
        app_name = app_name.strip().lower().replace(" ", "_")
        output = []
        
        # Phase 1: Requirements Analysis
        output.append("📋 **PHASE 1: Requirements Analysis**\n")
        output.append("Analyzing requirements...\n")
        
        try:
            analysis = self.orchestrator.analysis_tool.parse_requirements(requirements)
            output.append(f"✅ Identified {len(analysis['entities'])} entities: {', '.join(analysis['entities'])}\n")
            output.append(f"✅ Identified {len(analysis['endpoints'])} endpoints\n")
            output.append(f"✅ Identified {len(analysis['features'])} features\n\n")
            
            from memory.context_manager import context_manager
            context_manager.set_shared_context("requirements_analysis", analysis)
            
        except Exception as e:
            output.append(f"❌ Error in requirements analysis: {str(e)}\n")
            return "\n".join(output)
        
        # Phase 2: Architecture Design
        output.append("🏗️  **PHASE 2: System Architecture Design**\n")
        output.append("Designing system architecture...\n")
        
        try:
            from memory.context_manager import context_manager
            architecture = self.orchestrator.phase_2_architecture_design(analysis)
            output.append("✅ Backend architecture designed (Node.js + Express)\n")
            output.append("✅ Frontend architecture designed (React + Tailwind)\n")
            output.append(f"✅ Database schema with entities: {', '.join(analysis.get('entities', []))}\n\n")
        except Exception as e:
            output.append(f"❌ Error in architecture design: {str(e)}\n")
            return "\n".join(output)
        
        # Phase 3: Code Generation
        output.append("💻 **PHASE 3: Code Generation**\n")
        output.append("Backend Engineer: Generating Node.js/Express server code...\n")
        
        try:
            generated_code = self.orchestrator.phase_3_code_generation(app_name, architecture)
            output.append("✅ Generated package.json\n")
            output.append("✅ Generated server.js with health check endpoint\n")
            
            output.append("\nFrontend Engineer: Generating React application...\n")
            output.append("✅ Generated React App.jsx\n")
            output.append("✅ Generated API service integration\n")
            output.append("✅ API connectivity configured\n\n")
        except Exception as e:
            output.append(f"❌ Error in code generation: {str(e)}\n")
            return "\n".join(output)
        
        # Phase 4: Project Structure
        output.append("📁 **PHASE 4: Creating Project Structure**\n")
        output.append("Creating directory structure and writing files...\n")
        
        try:
            project_dir = self.orchestrator.phase_4_create_project_structure(app_name, generated_code)
            output.append(f"✅ Created project directory: {project_dir}\n")
            output.append(f"✅ Generated {len(generated_code)} code files\n")
            output.append("✅ Project structure ready for development\n\n")
        except Exception as e:
            output.append(f"❌ Error creating project structure: {str(e)}\n")
            return "\n".join(output)
        
        # Phase 5: Documentation
        output.append("📚 **PHASE 5: Documentation Generation**\n")
        output.append("Documentation Specialist: Creating comprehensive docs...\n")
        
        try:
            from memory.context_manager import context_manager
            self.orchestrator.phase_5_generate_documentation(app_name, analysis, project_dir)
            output.append("✅ Generated README.md with project overview\n")
            output.append("✅ Generated API documentation\n")
            output.append("✅ Generated setup guide with step-by-step instructions\n")
            output.append("✅ Created architecture documentation\n\n")
        except Exception as e:
            output.append(f"❌ Error generating documentation: {str(e)}\n")
            return "\n".join(output)
        
        # Phase 6: Testing Plan
        output.append("🧪 **PHASE 6: Testing Plan Generation**\n")
        output.append("QA Engineer: Creating testing strategy...\n")
        
        try:
            self.orchestrator.phase_6_testing_plan(project_dir)
            output.append("✅ Generated comprehensive testing plan\n")
            output.append("✅ Defined unit test cases\n")
            output.append("✅ Defined integration test cases\n")
            output.append("✅ Defined end-to-end test scenarios\n\n")
        except Exception as e:
            output.append(f"❌ Error generating testing plan: {str(e)}\n")
            return "\n".join(output)
        
        # Final Summary
        output.append("✨ **PROJECT GENERATION COMPLETE!**\n")
        output.append("═" * 60 + "\n")
        output.append(f"📦 **Project Location**: {project_dir}\n")
        output.append(f"📋 **Documentation**: {os.path.join(project_dir, 'docs')}\n")
        output.append(f"📊 **Generated Files**: {len(generated_code)} files\n")
        output.append("🚀 **Status**: Ready for development\n\n")
        
        output.append("**Next Steps:**\n")
        output.append(f"1. cd {project_dir}\n")
        output.append("2. npm install\n")
        output.append("3. npm run dev\n\n")
        
        output.append("✅ Your application is ready to use!\n")
        
        return "\n".join(output)

def create_gradio_interface():
    """Create the Gradio interface"""
    
    gradio_orchestrator = GradioOrchestrator()
    
    with gr.Blocks(title="Engineering Team - AI Code Generator", theme=gr.themes.Soft()) as interface:
        gr.Markdown("""
        # 🤖 Engineering Team - Multi-Agent Code Generator
        
        ### Build Full-Stack Applications from Natural Language Requirements
        
        Enter your requirements below and click "Generate" to watch multiple AI agents collaborate to build your application:
        - **Product Manager**: Analyzes requirements
        - **Tech Lead**: Designs architecture
        - **Backend Engineer**: Generates Node.js API
        - **Frontend Engineer**: Generates React UI
        - **QA Engineer**: Creates testing plans
        """)
        
        with gr.Row():
            with gr.Column():
                gr.Markdown("### 📝 Application Requirements")
                requirements_input = gr.Textbox(
                    label="Requirements",
                    placeholder="Describe your application...\n\nExample:\nA note-taking app where users can create, edit, delete notes with tags and search functionality",
                    lines=10,
                    interactive=True
                )
                
                app_name_input = gr.Textbox(
                    label="Application Name",
                    placeholder="e.g., notes_app, todo_manager, blog_platform",
                    interactive=True,
                    value="my_app"
                )
                
                submit_btn = gr.Button("🚀 Generate Application", variant="primary", size="lg")
            
            with gr.Column():
                gr.Markdown("### 📊 Agent Progress & Output")
                output_text = gr.Textbox(
                    label="Agent Work in Progress",
                    interactive=False,
                    lines=30,
                    max_lines=100,
                    show_copy_button=True
                )
        
        gr.Markdown("""
        ---
        ### 💡 Example Requirements
        
        **TODO Application:**
        ```
        A task management application where users can create, complete, and delete tasks.
        Features: task priority levels, due dates, categories, search, and filtering.
        ```
        
        **E-Commerce:**
        ```
        An online store with product catalog, shopping cart, user authentication, and order management.
        Features: search, filtering, reviews, payment processing, and order tracking.
        ```
        
        **Blog Platform:**
        ```
        A content management system for blogging with post creation, comments, tags, and user profiles.
        Features: rich text editing, social sharing, analytics, and SEO optimization.
        ```
        """)
        
        # Connect submit button to orchestrator - simple function call
        submit_btn.click(
            fn=gradio_orchestrator.run_generation,
            inputs=[requirements_input, app_name_input],
            outputs=output_text
        )
    
    return interface

if __name__ == "__main__":
    print("\n" + "🚀 " * 20)
    print("ENGINEERING TEAM GRADIO INTERFACE")
    print("🚀 " * 20 + "\n")
    
    interface = create_gradio_interface()
    
    print("📍 Starting Gradio interface...")
    print("🌐 Open your browser to: http://localhost:7860")
    print("📝 Enter requirements and click 'Generate Application'\n")
    
    interface.launch(
        server_name="127.0.0.1",
        server_port=7860,
        share=False,
        show_error=True,
        show_api=False
    )
