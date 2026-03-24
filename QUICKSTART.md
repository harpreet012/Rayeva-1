# Quick Start Guide

## ⚡ 5-Minute Setup

### Step 1: Create Virtual Environment
```bash
# Navigate to project directory
cd c:\Users\ASUS\OneDrive\Desktop\Rayeva

# Create virtual environment
python -m venv venv

# Activate it (Windows)
venv\Scripts\activate
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Configure Environment
```bash
# Copy the example file
copy .env.example .env

# Edit .env and add your OpenAI API key:
# OPENAI_API_KEY=sk-your-actual-key-here
notepad .env
```

**How to get OpenAI API key:**
1. Go to https://platform.openai.com/account/api-keys
2. Create new secret key
3. Copy it to your .env file

### Step 4: Verify Setup
```bash
python test_setup.py
```

Should see: "🎉 All checks passed!"

### Step 5: Run Application
```bash
python app.py
```

Open browser to: **http://localhost:5000**

## 🧪 Test Both Modules

### Category Generator
1. Click "Category Generator" 
2. Enter product:
   - **Name**: "Bamboo Coffee Cup"
   - **Description**: "Eco-friendly bamboo cup with natural cork sleeve, biodegradable and compostable"
3. Click "Generate Categories & Tags"
4. See results appear in seconds!

### Impact Reporter
1. Click "Impact Reporter"
2. Enter order:
   - **Order ID**: "ORD-TEST-001"
   - **Product**: "Bamboo Coffee Cup"
   - **Quantity**: 100
3. Click "Generate Impact Report"
4. View environmental impact calculations

## 📊 Example Output

### Category Generation Result
```json
{
  "success": true,
  "primary_category": "Home & Living",
  "sub_category": "Drinkware",
  "seo_tags": ["bamboo", "coffee", "cup", "eco-friendly", "sustainable", "reusable", "biodegradable", "natural"],
  "sustainability_filters": ["plastic-free", "compostable", "biodegradable"]
}
```

### Impact Report Result
```json
{
  "success": true,
  "plastic_saved_kg": 15.0,
  "carbon_avoided_kg": 85.0,
  "impact_statement": "Your purchase of 100 Bamboo Coffee Cups has prevented 15kg of plastic from entering our oceans and offset 85kg of CO2 emissions. That's equivalent to planting 5 trees!"
}
```

## 🔧 Common Issues & Fixes

### Virtual environment not activated?
```bash
# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### Port 5000 in use?
```bash
# Edit app.py and change:
app.run(debug=True, host='0.0.0.0', port=5001)  # Use 5001 instead
```

### API key not working?
```bash
# Check your .env file exists and has correct format
cat .env

# Verify key is valid (starts with sk-):
# https://platform.openai.com/account/api-keys
```

### Database errors?
```bash
# Delete database and start fresh
del sustainability_commerce.db
python app.py
```

## 📡 API Testing (Using Postman or curl)

### Generate Categories
```bash
curl -X POST http://localhost:5000/api/categories/generate \
  -H "Content-Type: application/json" \
  -d '{
    "product_name": "Recycled Notebook",
    "product_description": "Beautifully designed notebook made from 100% recycled paper with eco-friendly binding."
  }'
```

### Generate Impact Report
```bash
curl -X POST http://localhost:5000/api/impact/generate \
  -H "Content-Type: application/json" \
  -d '{
    "order_id": "ORD-12345",
    "product_name": "Recycled Notebook",
    "quantity": 50
  }'
```

## 📚 Key Concepts

### Clean Architecture
- **Presentation**: Frontend HTML/CSS/JS
- **API Layer**: Flask routes with validation
- **Business Logic**: CategoryGenerator & ImpactReporter classes
- **AI Service**: OpenAI integration
- **Data Layer**: SQLAlchemy models

### Database Tables
- **ProductCategory**: Stores categorization results
- **SustainabilityReport**: Stores impact reports
- **PromptLog**: Logs all AI prompts/responses for debugging

### Configuration
- All secrets in `.env` file (never hardcoded)
- Customizable categories and filters in `config.py`
- Impact formulas configurable: 0.15 kg plastic, 0.85 kg CO2 per unit

## 🎯 Architecture Diagram

```
┌──────────────────────────────────────┐
│   Browser (Frontend)                 │
│   HTML/CSS/JavaScript                │
└──────────┬───────────────────────────┘
           │ HTTP Requests
┌──────────▼───────────────────────────┐
│   Flask API Routes                   │
│   /api/categories/generate           │
│   /api/impact/generate               │
└──────────┬───────────────────────────┘
           │
┌──────────▼───────────────────────────┐
│   Business Logic Layer               │
│   CategoryGenerator                  │
│   ImpactReporter                     │
└──────────┬───────────────────────────┘
           │
┌──────────▼───────────────────────────┐
│   AI Service Layer                   │
│   OpenAI GPT-3.5 Integration         │
└──────────┬───────────────────────────┘
           │
┌──────────▼───────────────────────────┐
│   SQLAlchemy ORM                     │
│   SQLite Database                    │
└──────────────────────────────────────┘
```

## 📖 Next Steps

1. **Explore the codebase**: Read through the Python files to understand the architecture
2. **Customize categories**: Edit config.py to add your own product categories
3. **Tune impact formulas**: Adjust plastic/carbon values in config.py
4. **Add more features**: Extend the system with batch processing, webhooks, etc.
5. **Deploy**: Use Heroku, AWS, or any Python-hosting service

## 🔗 Useful Links

- Flask: https://flask.palletsprojects.com/
- OpenAI API: https://platform.openai.com/docs/
- SQLAlchemy: https://docs.sqlalchemy.org/
- RESTful API Best Practices: https://restfulapi.net/

## 💬 Prompt Engineering Tips

The system uses carefully engineered prompts. To understand them:
1. Check `ai_service.py` for `_create_category_generation_prompt()`
2. Check `ai_service.py` for `_create_impact_statement_prompt()`
3. View actual prompts in PromptLog database table

## 📊 Monitor Logs

View AI interactions:
```python
# Open Python shell in project directory
python

from models import PromptLog, db
from app import create_app

app = create_app()
with app.app_context():
    # Get recent logs
    logs = PromptLog.query.order_by(PromptLog.created_at.desc()).limit(5).all()
    for log in logs:
        print(f"Module: {log.module}")
        print(f"Status: {log.status}")
        print(f"Prompt: {log.prompt[:100]}...")
        print("---")
```

## ✅ You're All Set!

Your AI-powered sustainability commerce system is ready to use! 🌱

Start with: `python app.py`

Happy coding! 🚀
