#!/usr/bin/env python3
"""
Example usage of the ReplitProjectCreator for generating comprehensive project plans.
This demonstrates how to create detailed planning documents before any coding begins.
"""

from replit_creator import ReplitProjectCreator

def main():
    creator = ReplitProjectCreator()
    
    print("🎯 Comprehensive Project Planning Examples")
    print("=" * 50)
    print("This tool generates detailed project plans and development guidelines.")
    print("Use these plans to guide your development process step by step.\n")
    
    # Example 1: Generate a comprehensive plan for a web app
    print("📋 Example 1: Todo App Planning")
    print("-" * 30)
    creator.generate_comprehensive_prompt(
        "TodoApp",
        "javascript",
        "web_app",
        "A modern todo list application with add, delete, edit, and mark complete functionality. Include local storage, responsive design, and smooth animations."
    )
    print()
    
    # Example 2: Generate a comprehensive plan for a game
    print("📋 Example 2: Snake Game Planning")
    print("-" * 30)
    creator.generate_comprehensive_prompt(
        "Snake",
        "javascript",
        "game",
        "Classic snake game with scoring, increasing speed, collision detection, and restart functionality. Include sound effects and visual feedback."
    )
    print()
    
    # Example 3: Generate a comprehensive plan for an API
    print("📋 Example 3: Weather API Planning")
    print("-" * 30)
    creator.generate_comprehensive_prompt(
        "WeatherAPI",
        "python",
        "api",
        "REST API that returns weather data for a given city. Include error handling, rate limiting, and comprehensive documentation."
    )
    print()
    
    # Example 4: Generate a comprehensive plan for a desktop app
    print("📋 Example 4: Calculator App Planning")
    print("-" * 30)
    creator.generate_comprehensive_prompt(
        "Calculator",
        "python",
        "desktop_app",
        "Simple calculator with GUI using tkinter. Include basic operations, clear function, and error handling for invalid inputs."
    )
    print()
    
    # Example 5: Generate a comprehensive plan for a mobile app
    print("📋 Example 5: Fitness Tracker Planning")
    print("-" * 30)
    creator.generate_comprehensive_prompt(
        "FitnessTracker",
        "javascript",
        "mobile_app",
        "Mobile-friendly fitness tracking app to track workouts, calories, and progress. Include data visualization and goal setting."
    )
    print()
    
    print("=" * 50)
    print("✅ All comprehensive project plans generated successfully!")
    print("\n📁 Check the 'prompts/' folder for your generated planning prompts:")
    print("   • TodoApp_web_app_javascript_planning_prompt.txt")
    print("   • Snake_game_javascript_planning_prompt.txt")
    print("   • WeatherAPI_api_python_planning_prompt.txt")
    print("   • Calculator_desktop_app_python_planning_prompt.txt")
    print("   • FitnessTracker_mobile_app_javascript_planning_prompt.txt")
    
    print("\n🔧 Next steps:")
    print("1. Review the generated planning prompts in the 'prompts/' folder")
    print("2. Edit them to add specific requirements or preferences")
    print("3. Use them with any AI service (OpenAI, Claude, etc.)")
    print("4. The AI will generate comprehensive project plans with:")
    print("   • Requirements analysis")
    print("   • Architecture planning")
    print("   • Development roadmap")
    print("   • Implementation guidelines")
    print("   • Technical specifications")
    
    print("\n💡 Benefits of this approach:")
    print("• Get thorough planning before any coding begins")
    print("• Understand the full scope and requirements upfront")
    print("• Create actionable development roadmaps")
    print("• Ensure proper architecture and design decisions")
    print("• Reduce development time and avoid rework")

if __name__ == "__main__":
    main() 