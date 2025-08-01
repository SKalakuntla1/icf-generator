# Automated Project Planning with AI

## 🚀 Quick Start

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Set up API keys
Create a `.env` file in the project root with your API keys:
```
OPENAI_API_KEY=sk-your-actual-openai-key-here
ANTHROPIC_API_KEY=sk-ant-your-actual-claude-key-here
REPLIT_TOKEN=your-replit-token-here  # Optional
```

### 3. Test your setup
```bash
python test_setup.py
```

### 4. Generate comprehensive project plans
```bash
python generate_prompts.py
```

### 5. Create your first project plan (optional)
```bash
python example_usage.py
```

## 📁 Project Structure
```
Hexaware/
├── replit_creator.py         # Main project planning generator class
├── generate_prompts.py       # Generate comprehensive planning prompts (recommended)
├── example_usage.py          # Direct project planning examples
├── test_setup.py            # Test script to verify setup
├── requirements.txt          # Python dependencies
├── README.md                # This file
├── .env                     # Your API keys (create this)
├── prompts/                 # Generated planning prompts will be saved here
└── generated_projects/      # Generated project plans will be saved here
```

## 🎯 What This Does

This tool generates **comprehensive project plans and development guidelines** for creating complete, production-ready projects. No back-and-forth prompting needed!

### Two Main Functions:

1. **Generate Comprehensive Planning Prompts** (Recommended)
   - Creates detailed planning prompts you can review and edit
   - No API calls needed - works offline
   - Use with any AI service (OpenAI, Claude, etc.)
   - Perfect for refining requirements before planning

2. **Direct Project Planning Creation** (Optional)
   - Creates comprehensive project plans directly using AI APIs
   - Requires API keys and internet connection
   - Generates detailed planning documents in one shot

### What You Get in Each Project Plan:
- ✅ **Requirements Analysis**: Functional and non-functional requirements
- ✅ **Architecture Planning**: System design and component breakdown
- ✅ **Technology Stack**: Recommended technologies with justification
- ✅ **Development Roadmap**: Phase-by-phase implementation plan
- ✅ **Implementation Guidelines**: Step-by-step development procedures
- ✅ **Technical Specifications**: Detailed technical requirements
- ✅ **Testing Strategy**: Quality assurance and testing approach
- ✅ **Deployment Plan**: Deployment and release procedures

### Project Types Supported:
- **web_app**: Web applications (React, Vue, vanilla JS, etc.)
- **game**: Games (Snake, Tetris, 2048, etc.)
- **api**: REST APIs and backend services
- **desktop_app**: Desktop applications with GUI
- **mobile_app**: Mobile applications
- **cli**: Command-line tools
- **library**: Code libraries and packages

### Programming Languages:
- JavaScript, Python, HTML/CSS, TypeScript, Java, C++, and more

## 💡 Usage Examples

### Generate Comprehensive Planning Prompts (Recommended)
```python
from replit_creator import ReplitProjectCreator

creator = ReplitProjectCreator()

# Generate a detailed planning prompt for a todo app
creator.generate_comprehensive_prompt("TodoApp", "javascript", "web_app", "A todo list with add, delete, and mark complete")

# Generate a detailed planning prompt for a game
creator.generate_comprehensive_prompt("Snake", "javascript", "game", "Classic snake game with scoring")

# Generate a detailed planning prompt for an API
creator.generate_comprehensive_prompt("WeatherAPI", "python", "api", "REST API that returns weather data")
```

### Direct Project Planning Creation (Optional)
```python
# Create comprehensive project plans directly (requires API keys)
creator.create_complete_project("TodoApp", "javascript", "openai", "web_app", "A todo list with add, delete, and mark complete")
```

## 🎁 What You Get

Each generated project plan includes:
- ✅ Comprehensive requirements analysis
- ✅ Detailed architecture planning
- ✅ Technology stack recommendations
- ✅ Phase-by-phase development roadmap
- ✅ Step-by-step implementation guidelines
- ✅ Technical specifications and standards
- ✅ Testing and quality assurance strategy
- ✅ Deployment and release planning
- ✅ Risk assessment and mitigation strategies

## 🔧 Troubleshooting

### Test Your Setup
```bash
python test_setup.py
```

### Common Issues:
1. **Missing dependencies**: Run `pip install -r requirements.txt`
2. **No API keys**: Create `.env` file with your keys
3. **API errors**: Check your API key is valid and has credits

## 💰 Cost Estimate

- **OpenAI GPT-4**: ~$0.10-$0.30 per project plan
- **OpenAI GPT-3.5**: ~$0.02-$0.05 per project plan  
- **Claude**: ~$0.05-$0.15 per project plan

## 🚀 Ready to Go!

1. **Get API keys** from OpenAI and/or Claude
2. **Add them to `.env`**
3. **Run `python test_setup.py`** to verify everything works
4. **Run `python example_usage.py`** to create your first project plan!

Your generated project plans will appear in the `generated_projects/` folder as comprehensive planning documents that guide the entire development process. 