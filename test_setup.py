#!/usr/bin/env python3
"""
Test script to verify the setup is working correctly.
This script checks dependencies and configuration without making API calls.
"""

import sys
import os

def test_imports():
    """Test if all required packages can be imported"""
    print("🔍 Testing imports...")
    
    try:
        import requests
        print("✅ requests imported successfully")
    except ImportError:
        print("❌ requests not found. Run: pip install requests")
        return False
    
    try:
        import dotenv
        print("✅ python-dotenv imported successfully")
    except ImportError:
        print("❌ python-dotenv not found. Run: pip install python-dotenv")
        return False
    
    return True

def test_env_file():
    """Test if .env file exists and has the right format"""
    print("\n🔍 Testing .env file...")
    
    if not os.path.exists('.env'):
        print("❌ .env file not found")
        print("📝 Create a .env file with your API keys:")
        print("OPENAI_API_KEY=your_openai_key_here")
        print("ANTHROPIC_API_KEY=your_claude_key_here")
        print("REPLIT_TOKEN=your_replit_token_here  # Optional")
        return False
    
    print("✅ .env file exists")
    
    # Check if keys are set (not the placeholder values)
    from dotenv import load_dotenv
    load_dotenv()
    
    openai_key = os.getenv('OPENAI_API_KEY')
    claude_key = os.getenv('ANTHROPIC_API_KEY')
    
    if not openai_key or openai_key == 'your_openai_key_here':
        print("⚠️  OPENAI_API_KEY not set or still has placeholder value")
    else:
        print("✅ OPENAI_API_KEY is set")
    
    if not claude_key or claude_key == 'your_claude_key_here':
        print("⚠️  ANTHROPIC_API_KEY not set or still has placeholder value")
    else:
        print("✅ ANTHROPIC_API_KEY is set")
    
    return True

def test_replit_creator():
    """Test if ReplitProjectCreator can be imported and instantiated"""
    print("\n🔍 Testing ReplitProjectCreator...")
    
    try:
        from replit_creator import ReplitProjectCreator
        creator = ReplitProjectCreator()
        print("✅ ReplitProjectCreator imported and instantiated successfully")
        return True
    except Exception as e:
        print(f"❌ Error with ReplitProjectCreator: {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 Testing Automated Project Creator Setup\n")
    
    tests = [
        test_imports,
        test_env_file,
        test_replit_creator
    ]
    
    all_passed = True
    for test in tests:
        if not test():
            all_passed = False
    
    print("\n" + "="*50)
    if all_passed:
        print("🎉 All tests passed! Your setup is ready.")
        print("\n📝 Next steps:")
        print("1. Add your API keys to the .env file")
        print("2. Run: python example_usage.py")
        print("3. Check the generated_projects/ folder for your projects")
    else:
        print("❌ Some tests failed. Please fix the issues above.")
        print("\n💡 Common fixes:")
        print("- Run: pip install -r requirements.txt")
        print("- Create .env file with your API keys")
    
    return all_passed

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 