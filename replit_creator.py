import os
import requests
import json
from dotenv import load_dotenv

class ReplitProjectCreator:
    def __init__(self):
        load_dotenv()
        self.openai_key = os.getenv('OPENAI_API_KEY')
        self.claude_key = os.getenv('ANTHROPIC_API_KEY')
        self.replit_token = os.getenv('REPLIT_TOKEN')

    def create_complete_project(self, project_name, language, provider, project_type="web_app", description=""):
        """
        Create a comprehensive project plan using AI
        
        Args:
            project_name (str): Name of the project (e.g., "TodoApp", "Calculator", "Blog")
            language (str): Programming language (e.g., "javascript", "python", "html")
            provider (str): AI provider ("openai" or "claude")
            project_type (str): Type of project (e.g., "web_app", "game", "api", "desktop_app", "mobile_app")
            description (str): Additional description of what the project should do
        """
        if provider.lower() == 'openai':
            return self._create_with_openai(project_name, language, project_type, description)
        elif provider.lower() == 'claude':
            return self._create_with_claude(project_name, language, project_type, description)
        else:
            raise ValueError('Provider must be "openai" or "claude"')

    def generate_comprehensive_prompt(self, project_name, language, project_type="web_app", description=""):
        """
        Generate a comprehensive planning prompt for project creation without making API calls
        
        Args:
            project_name (str): Name of the project
            language (str): Programming language
            project_type (str): Type of project
            description (str): Additional description
            
        Returns:
            str: Comprehensive planning prompt that can be used with any AI service
        """
        prompt = self._build_comprehensive_prompt(project_name, language, project_type, description)
        
        # Save the prompt to a file for easy access
        prompt_filename = f"prompts/{project_name}_{project_type}_{language}_planning_prompt.txt"
        os.makedirs("prompts", exist_ok=True)
        
        with open(prompt_filename, 'w', encoding='utf-8') as f:
            f.write(f"# Comprehensive Planning Prompt for {project_name}\n")
            f.write(f"# Project Type: {project_type}\n")
            f.write(f"# Language: {language}\n")
            f.write(f"# Description: {description}\n")
            f.write("\n" + "="*80 + "\n\n")
            f.write(prompt)
        
        print(f"📝 Comprehensive planning prompt generated and saved to: {prompt_filename}")
        print(f"📋 Prompt length: {len(prompt)} characters")
        print(f"🔍 You can now review and edit this planning prompt before using it with any AI service")
        
        return prompt

    def _create_with_openai(self, project_name, language, project_type, description):
        if not self.openai_key:
            raise ValueError("OpenAI API key not found. Please set OPENAI_API_KEY in your .env file.")
        
        prompt = self._build_comprehensive_prompt(project_name, language, project_type, description)
        
        headers = {
            "Authorization": f"Bearer {self.openai_key}",
            "Content-Type": "application/json"
        }
        
        data = {
            "model": "gpt-4",
            "messages": [
                {
                    "role": "system",
                    "content": "You are an expert software architect and project manager who creates comprehensive project plans and development guidelines. You must provide detailed planning documents that guide the entire development process before any coding begins."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "temperature": 0.1,
            "max_tokens": 8000
        }
        
        try:
            response = requests.post("https://api.openai.com/v1/chat/completions", headers=headers, json=data)
            response.raise_for_status()
            
            result = response.json()
            generated_plan = result['choices'][0]['message']['content']
            
            # Save the generated project plan
            self._save_project_plan(project_name, generated_plan)
            
            print(f"✅ Successfully created comprehensive project plan for {project_name} using OpenAI!")
            return True
            
        except requests.exceptions.RequestException as e:
            print(f"❌ Error calling OpenAI API: {e}")
            return False

    def _create_with_claude(self, project_name, language, project_type, description):
        if not self.claude_key:
            raise ValueError("Claude API key not found. Please set ANTHROPIC_API_KEY in your .env file.")
        
        prompt = self._build_comprehensive_prompt(project_name, language, project_type, description)
        
        headers = {
            "x-api-key": self.claude_key,
            "Content-Type": "application/json",
            "anthropic-version": "2023-06-01"
        }
        
        data = {
            "model": "claude-3-sonnet-20240229",
            "max_tokens": 8000,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        }
        
        try:
            response = requests.post("https://api.anthropic.com/v1/messages", headers=headers, json=data)
            response.raise_for_status()
            
            result = response.json()
            generated_plan = result['content'][0]['text']
            
            # Save the generated project plan
            self._save_project_plan(project_name, generated_plan)
            
            print(f"✅ Successfully created comprehensive project plan for {project_name} using Claude!")
            return True
            
        except requests.exceptions.RequestException as e:
            print(f"❌ Error calling Claude API: {e}")
            return False

    def _build_comprehensive_prompt(self, project_name, language, project_type, description):
        """Build a comprehensive prompt that generates detailed planning and procedural guidelines first"""
        
        base_prompt = f"""
You are an expert software architect and project manager. Create a COMPREHENSIVE PROJECT PLAN and DEVELOPMENT GUIDELINES for a {project_type} called "{project_name}" in {language}.

PROJECT DETAILS:
- Name: {project_name}
- Language: {language}
- Type: {project_type}
- Description: {description}

REQUIREMENTS - YOU MUST PROVIDE ALL OF THESE PLANNING ELEMENTS:

1. PROJECT REQUIREMENTS ANALYSIS:
   - Detailed functional requirements
   - Non-functional requirements (performance, security, scalability)
   - User stories and acceptance criteria
   - Technical constraints and considerations
   - Success metrics and evaluation criteria

2. ARCHITECTURE PLANNING:
   - System architecture overview
   - Component breakdown and responsibilities
   - Data flow and interaction patterns
   - Technology stack recommendations with justification
   - Integration points and external dependencies

3. DESIGN DECISIONS:
   - UI/UX design principles and guidelines
   - Database schema design (if applicable)
   - API design specifications (if applicable)
   - Security considerations and implementation approach
   - Error handling and edge case strategies

4. DEVELOPMENT ROADMAP:
   - Phase-by-phase development plan
   - Milestone definitions and deliverables
   - Risk assessment and mitigation strategies
   - Testing strategy and quality assurance approach
   - Deployment and release planning

5. IMPLEMENTATION GUIDELINES:
   - Step-by-step development procedures
   - Code organization and structure guidelines
   - Naming conventions and coding standards
   - File structure and project organization
   - Development environment setup requirements

6. TECHNICAL SPECIFICATIONS:
   - Detailed technical requirements
   - Performance benchmarks and targets
   - Security requirements and implementation details
   - Scalability considerations
   - Maintenance and support guidelines

SPECIFIC PLANNING REQUIREMENTS BY PROJECT TYPE:

{self._get_project_type_planning_requirements(project_type)}

OUTPUT FORMAT:
Provide a comprehensive project plan with the following structure:

=== PROJECT OVERVIEW ===
[High-level project description and objectives]

=== REQUIREMENTS ANALYSIS ===
[Detailed functional and non-functional requirements]

=== ARCHITECTURE PLAN ===
[System architecture and component design]

=== TECHNOLOGY STACK ===
[Recommended technologies with justification]

=== DEVELOPMENT ROADMAP ===
[Phase-by-phase implementation plan]

=== IMPLEMENTATION GUIDELINES ===
[Step-by-step development procedures]

=== TECHNICAL SPECIFICATIONS ===
[Detailed technical requirements and standards]

=== TESTING STRATEGY ===
[Quality assurance and testing approach]

=== DEPLOYMENT PLAN ===
[Deployment and release procedures]

Focus on creating a thorough, actionable plan that guides the entire development process before any coding begins.
"""

        return base_prompt

    def _get_project_type_planning_requirements(self, project_type):
        """Get specific planning requirements for each project type"""
        
        planning_requirements = {
            "web_app": """
- User interface design principles and responsive layout guidelines
- Frontend framework selection and justification (React, Vue, vanilla JS)
- Backend technology stack and API design considerations
- Database design and data modeling requirements
- Authentication and authorization planning
- Performance optimization strategies
- SEO and accessibility requirements
- Testing approach (unit, integration, e2e)
- Deployment and hosting considerations
""",
            "game": """
- Game mechanics and core gameplay loop design
- User experience and interface design guidelines
- Performance requirements and optimization strategies
- Input handling and control scheme design
- Audio design and sound management
- Visual design and animation planning
- Difficulty curve and progression design
- Save/load system and data persistence
- Testing strategy for game mechanics
""",
            "api": """
- API architecture and endpoint design principles
- Authentication and authorization strategy
- Data validation and error handling approach
- Database design and data modeling
- Rate limiting and security considerations
- Documentation and API versioning strategy
- Testing strategy (unit, integration, load testing)
- Monitoring and logging requirements
- Deployment and scaling considerations
""",
            "desktop_app": """
- GUI framework selection and justification
- Application architecture and component design
- File system integration and data management
- User preferences and configuration management
- Cross-platform compatibility considerations
- Performance and resource management
- Security and permission handling
- Testing strategy for desktop applications
- Distribution and installation planning
""",
            "mobile_app": """
- Mobile platform considerations (iOS/Android/Cross-platform)
- UI/UX design principles for mobile interfaces
- Performance optimization and battery efficiency
- Offline functionality and data synchronization
- Push notification strategy
- Device integration and permissions
- App store deployment and distribution
- Testing strategy for mobile applications
- Security and data privacy considerations
""",
            "cli": """
- Command-line interface design principles
- Argument parsing and validation strategy
- User experience and help system design
- Configuration management approach
- Error handling and user feedback
- Performance and resource usage considerations
- Testing strategy for command-line tools
- Distribution and installation planning
- Documentation and usage examples
""",
            "library": """
- Library architecture and modular design
- API design principles and interface planning
- Documentation strategy and examples
- Testing approach and quality assurance
- Version management and backward compatibility
- Performance and optimization considerations
- Distribution and packaging strategy
- Dependency management and requirements
- Community and contribution guidelines
"""
        }
        
        return planning_requirements.get(project_type, "Comprehensive project planning with proper architecture and implementation guidelines.")

    def _save_project_plan(self, project_name, generated_plan):
        """Save the generated project plan to files"""
        
        # Create project directory
        project_dir = f"generated_projects/{project_name}"
        os.makedirs(project_dir, exist_ok=True)
        
        # Save the comprehensive project plan
        plan_filename = f"{project_name}_comprehensive_plan.md"
        plan_path = os.path.join(project_dir, plan_filename)
        
        with open(plan_path, 'w', encoding='utf-8') as f:
            f.write(f"# Comprehensive Project Plan: {project_name}\n\n")
            f.write(generated_plan)
        
        print(f"📁 Project plan saved to: {plan_path}")
        print(f"📋 This comprehensive plan includes requirements analysis, architecture, roadmap, and implementation guidelines.")
        print(f"🚀 Use this plan to guide the development process step by step.") 