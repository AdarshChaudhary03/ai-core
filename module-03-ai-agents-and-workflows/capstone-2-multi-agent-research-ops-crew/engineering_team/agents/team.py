"""
Agent Definitions for Engineering Team
"""
from crewai import Agent, Task, Crew, LLM
from typing import Optional
from config import config

# Configure the Ollama LLM
ollama_llm = LLM(
    model=config.ollama.model,
    base_url=config.ollama.base_url,
    temperature=config.ollama.temperature,
)

class EngineeringTeam:
    """Multi-agent engineering team"""
    
    def __init__(self):
        """Initialize the engineering team with all agents"""
        self.pm_agent = self._create_pm_agent()
        self.backend_agent = self._create_backend_agent()
        self.frontend_agent = self._create_frontend_agent()
        self.tester_agent = self._create_tester_agent()
        self.tech_lead_agent = self._create_tech_lead_agent()
    
    def _create_pm_agent(self) -> Agent:
        """Create Project Manager Agent"""
        return Agent(
            role="Product Manager",
            goal="Define project scope, requirements, and success criteria",
            backstory="""You are an experienced Product Manager with expertise in 
            requirement analysis and project planning. You break down complex requirements 
            into actionable tasks for the engineering team.""",
            llm=ollama_llm,
            verbose=True,
        )
    
    def _create_tech_lead_agent(self) -> Agent:
        """Create Tech Lead Agent"""
        return Agent(
            role="Technical Lead",
            goal="Design system architecture and ensure technical best practices",
            backstory="""You are a technical architect with deep knowledge of modern 
            web development. You design scalable systems and ensure code quality standards.""",
            llm=ollama_llm,
            verbose=True,
        )
    
    def _create_backend_agent(self) -> Agent:
        """Create Backend Engineer Agent"""
        return Agent(
            role="Backend Engineer",
            goal="Build robust backend services with Node.js and SQLite",
            backstory="""You are a backend specialist with expertise in Node.js, 
            database design, and API development. You create REST APIs and manage data models.""",
            llm=ollama_llm,
            verbose=True,
        )
    
    def _create_frontend_agent(self) -> Agent:
        """Create Frontend Engineer Agent"""
        return Agent(
            role="Frontend Engineer",
            goal="Create responsive and intuitive user interfaces using React",
            backstory="""You are a frontend expert with expertise in React, CSS, 
            and UX principles. You build interactive interfaces that users love.""",
            llm=ollama_llm,
            verbose=True,
        )
    
    def _create_tester_agent(self) -> Agent:
        """Create QA/Tester Agent"""
        return Agent(
            role="QA Engineer",
            goal="Ensure application quality through comprehensive testing",
            backstory="""You are a QA specialist with expertise in test planning, 
            test automation, and bug identification. You ensure the application meets quality standards.""",
            llm=ollama_llm,
            verbose=True,
        )
    
    def create_planning_crew(self) -> Crew:
        """Create crew for planning phase"""
        task_analyze = Task(
            description="""Analyze the following requirements and break them down:
            Identify key entities, user stories, and business requirements.
            Provide structured output with features list and success criteria.""",
            agent=self.pm_agent,
            expected_output="Structured requirements analysis with features and success criteria"
        )
        
        task_architecture = Task(
            description="""Based on the analyzed requirements, design the system architecture:
            Define database schema, API endpoints, and frontend components.
            Ensure scalability and maintainability.""",
            agent=self.tech_lead_agent,
            expected_output="System architecture design with database schema and component list"
        )
        
        crew = Crew(
            agents=[self.pm_agent, self.tech_lead_agent],
            tasks=[task_analyze, task_architecture],
            verbose=True,
        )
        return crew
    
    def create_development_crew(self) -> Crew:
        """Create crew for development phase"""
        task_backend = Task(
            description="""Develop the Node.js backend based on the architecture:
            Create route handlers, controllers, and database models.
            Implement REST API endpoints.""",
            agent=self.backend_agent,
            expected_output="Backend code structure and API endpoint implementations"
        )
        
        task_frontend = Task(
            description="""Develop the React frontend based on the design:
            Create components, pages, and API service integration.
            Implement styling with Tailwind CSS.""",
            agent=self.frontend_agent,
            expected_output="Frontend component structure and page implementations"
        )
        
        crew = Crew(
            agents=[self.backend_agent, self.frontend_agent],
            tasks=[task_backend, task_frontend],
            verbose=True,
        )
        return crew
    
    def create_testing_crew(self) -> Crew:
        """Create crew for testing phase"""
        task_test = Task(
            description="""Create comprehensive test plans and test cases:
            Define unit tests, integration tests, and end-to-end tests.
            Identify edge cases and potential issues.""",
            agent=self.tester_agent,
            expected_output="Test plans and test case definitions"
        )
        
        crew = Crew(
            agents=[self.tester_agent],
            tasks=[task_test],
            verbose=True,
        )
        return crew
