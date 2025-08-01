#!/usr/bin/env python3
"""
Generate comprehensive prompts for project creation.
This script creates detailed prompts that you can review and edit before using with any AI service.
"""

from replit_creator import ReplitProjectCreator

def main():
    creator = ReplitProjectCreator()
    
    print("🎯 Comprehensive Prompt Generator")
    print("=" * 50)
    print("This tool generates detailed prompts for project creation.")
    print("You can review and edit these prompts before using them with any AI service.\n")
    
    # Example projects to generate prompts for
    projects = [
        {
            "name": "TodoApp",
            "language": "javascript",
            "type": "web_app",
            "description": "A modern todo list application with add, delete, edit, and mark complete functionality. Include local storage, responsive design, and smooth animations."
        },
        {
            "name": "Snake",
            "language": "javascript",
            "type": "game",
            "description": "Classic snake game with scoring, increasing speed, collision detection, and restart functionality. Include sound effects and visual feedback."
        },
        {
            "name": "WeatherAPI",
            "language": "python",
            "type": "api",
            "description": "REST API that returns weather data for a given city. Include error handling, rate limiting, and comprehensive documentation."
        },
        {
            "name": "Calculator",
            "language": "python",
            "type": "desktop_app",
            "description": "Simple calculator with GUI using tkinter. Include basic operations, clear function, and error handling for invalid inputs."
        },
        {
            "name": "FitnessTracker",
            "language": "javascript",
            "type": "mobile_app",
            "description": "Mobile-friendly fitness tracking app to track workouts, calories, and progress. Include data visualization and goal setting."
        }
    ]
    
    for i, project in enumerate(projects, 1):
        print(f"📝 Generating prompt {i}/{len(projects)}: {project['name']}")
        creator.generate_comprehensive_prompt(
            project['name'],
            project['language'],
            project['type'],
            project['description']
        )
        print()
    
    print("=" * 50)
    print("✅ All prompts generated successfully!")
    print("\n📁 Check the 'prompts/' folder for your generated prompts:")
    for project in projects:
        filename = f"prompts/{project['name']}_{project['type']}_{project['language']}_prompt.txt"
        print(f"   • {filename}")
    
    print("\n🔧 Next steps:")
    print("1. Review the generated prompts in the 'prompts/' folder")
    print("2. Edit them to add specific requirements or preferences")
    print("3. Use them with any AI service (OpenAI, Claude, etc.)")
    print("4. Copy the AI response and save it as your project files")
    
    print("\n💡 Tips:")
    print("• Add specific UI/UX requirements to the prompts")
    print("• Include preferred frameworks or libraries")
    print("• Specify coding style and conventions")
    print("• Add performance or security requirements")

if __name__ == "__main__":
    main() 