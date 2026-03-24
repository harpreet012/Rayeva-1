# 🌱 Sustainability Commerce System - File Index

## 📚 Documentation to Read First

Start with these in order:

1. **[QUICKSTART.md](QUICKSTART.md)** ⭐ START HERE
   - 5-minute setup guide
   - Quick installation steps
   - Example testing
   - Common issues and fixes

2. **[README.md](README.md)** - Complete System Documentation
   - Feature overview
   - Getting started guide
   - API documentation
   - Troubleshooting
   - Deployment guide

3. **[ARCHITECTURE.md](ARCHITECTURE.md)** - Technical Deep Dive
   - System architecture diagrams
   - Data flow diagrams
   - Layer descriptions
   - Design patterns used

4. **[COMPLETION_SUMMARY.md](COMPLETION_SUMMARY.md)** - Project Overview
   - What's included
   - Design principles
   - Technology stack
   - Future enhancements

5. **[IMPLEMENTATION_CHECKLIST.md](IMPLEMENTATION_CHECKLIST.md)** - Complete Feature List
   - All implemented features
   - Checklist of components
   - Quality assurance checklist

---

## 🚀 Quick Start Files

| File | Purpose | Status |
|------|---------|--------|
| [setup.bat](setup.bat) | Windows setup automation | ✅ Ready |
| [setup.sh](setup.sh) | macOS/Linux setup automation | ✅ Ready |
| [test_setup.py](test_setup.py) | Verify installation | ✅ Ready |
| [.env.example](.env.example) | Environment template | ✅ Ready |

**To get started:**
```bash
# Windows
setup.bat

# macOS/Linux
bash setup.sh

# Verify setup
python test_setup.py
```

---

## 🔧 Backend Files

### Core Application
| File | Purpose | Lines |
|------|---------|-------|
| [app.py](app.py) | Flask app factory | 60 |
| [config.py](config.py) | Configuration management | 80 |
| [models.py](models.py) | Database models (3 tables) | 120 |
| [routes.py](routes.py) | API endpoints (9 routes) | 180 |

### Business Logic
| File | Purpose | Lines |
|------|---------|-------|
| [business_logic.py](business_logic.py) | Core business logic | 280 |
| [ai_service.py](ai_service.py) | AI/OpenAI integration | 250 |

### Configuration
| File | Purpose |
|------|---------|
| [requirements.txt](requirements.txt) | Python dependencies |
| [.env.example](.env.example) | Environment template |
| [.env](.env) | ⚠️ CREATE THIS FILE with your API key |

---

## 🎨 Frontend Files

### HTML Templates
| File | Purpose | Features |
|------|---------|----------|
| [templates/index.html](templates/index.html) | Dashboard home | Hero, module cards, features |
| [templates/categories.html](templates/categories.html) | Category generator | Form, results, history |
| [templates/impact.html](templates/impact.html) | Impact reporter | Form, metrics, history |

### Styling
| File | Purpose | Size |
|------|---------|------|
| [static/css/style.css](static/css/style.css) | Responsive design | 600+ lines |

### JavaScript Logic
| File | Purpose | Functions |
|------|---------|-----------|
| [static/js/categories.js](static/js/categories.js) | Category module | Form handling, API calls, history |
| [static/js/impact.js](static/js/impact.js) | Impact module | Form handling, API calls, history |

---

## 📊 Database Files

### Auto-Generated On First Run
- **sustainability_commerce.db** - SQLite database
  - ProductCategory table (product categorization results)
  - SustainabilityReport table (impact reports)
  - PromptLog table (AI interaction logs)

---

## 📁 Directory Structure

```
Rayeva/
├── Documentation/
│   ├── README.md                          # Main documentation
│   ├── QUICKSTART.md                      # 5-minute setup
│   ├── ARCHITECTURE.md                    # Technical details
│   ├── COMPLETION_SUMMARY.md              # Project summary
│   ├── IMPLEMENTATION_CHECKLIST.md        # Feature checklist
│   └── FILE_INDEX.md                      # This file
│
├── Setup Scripts/
│   ├── setup.bat                          # Windows automated setup
│   ├── setup.sh                           # Unix/Linux/macOS setup
│   └── test_setup.py                      # Verify installation
│
├── Configuration/
│   ├── .env.example                       # Environment template
│   ├── .env                               # ⚠️ CREATE THIS
│   ├── config.py                          # App configuration
│   └── requirements.txt                   # Python dependencies
│
├── Backend/
│   ├── app.py                             # Flask app factory
│   ├── models.py                          # Database models
│   ├── routes.py                          # API endpoints
│   ├── business_logic.py                  # Business logic
│   └── ai_service.py                      # AI integration
│
├── Frontend/
│   ├── templates/
│   │   ├── index.html                     # Dashboard
│   │   ├── categories.html                # Category generator
│   │   └── impact.html                    # Impact reporter
│   └── static/
│       ├── css/
│       │   └── style.css                  # Styling
│       └── js/
│           ├── categories.js              # Category logic
│           └── impact.js                  # Impact logic
│
└── Data/ (Auto-created)
    └── sustainability_commerce.db         # SQLite database
```

---

## 🎯 Recommended Reading Order

### For New Users
1. [QUICKSTART.md](QUICKSTART.md) - Get it running in 5 minutes
2. [README.md](README.md) - Understand what you have
3. Test both modules in the browser
4. [COMPLETION_SUMMARY.md](COMPLETION_SUMMARY.md) - See what's included

### For Developers
1. [ARCHITECTURE.md](ARCHITECTURE.md) - Understand the design
2. [README.md](README.md) - API documentation
3. Read code in this order:
   - [config.py](config.py) - Configuration
   - [models.py](models.py) - Database schema
   - [ai_service.py](ai_service.py) - AI integration
   - [business_logic.py](business_logic.py) - Core logic
   - [routes.py](routes.py) - API endpoints
4. [IMPLEMENTATION_CHECKLIST.md](IMPLEMENTATION_CHECKLIST.md) - See all features

### For Deployment
1. [README.md](README.md#-deployment) - Deployment section
2. [ARCHITECTURE.md](ARCHITECTURE.md) - Scaling considerations
3. [COMPLETION_SUMMARY.md](COMPLETION_SUMMARY.md#-productionready-features) - Production features

---

## 🔑 Key Components Explained

### Modules (What does what)
- **Module 1: Category Generator** ([business_logic.py](business_logic.py#L24))
  - Categorizes products using AI
  - Generates SEO tags
  - Suggests sustainability attributes
  
- **Module 2: Impact Reporter** ([business_logic.py](business_logic.py#L105))
  - Calculates environmental impact
  - Generates impact narratives
  - Tracks sustainability metrics

### Layers (How it's organized)
| Layer | Files | Purpose |
|-------|-------|---------|
| **Presentation** | templates/ + static/ | User interface |
| **API** | routes.py | HTTP endpoints |
| **Business Logic** | business_logic.py | Core functionality |
| **AI Service** | ai_service.py | OpenAI integration |
| **Models** | models.py | Database schema |

---

## 🧪 Testing Resources

### Verify Installation
```bash
python test_setup.py
```

### Test API Endpoints
See [QUICKSTART.md#-api-testing](QUICKSTART.md#-api-testing-using-postman-or-curl)

### Test User Flows
See [QUICKSTART.md#-test-both-modules](QUICKSTART.md#-test-both-modules)

---

## 📖 Code Examples

### Generate Categories (API Call)
```bash
curl -X POST http://localhost:5000/api/categories/generate \
  -H "Content-Type: application/json" \
  -d '{"product_name":"Bamboo Cup","product_description":"Eco-friendly cup"}'
```

### Generate Impact Report (API Call)
```bash
curl -X POST http://localhost:5000/api/impact/generate \
  -H "Content-Type: application/json" \
  -d '{"order_id":"ORD-001","product_name":"Bamboo Cup","quantity":100}'
```

### View Logs (Python)
```python
from models import PromptLog
from app import create_app
app = create_app()
with app.app_context():
    logs = PromptLog.query.all()
    for log in logs:
        print(f"Module: {log.module}, Status: {log.status}")
```

---

## 🔒 Security Files

| File | Security Feature |
|------|-----------------|
| [.env.example](.env.example) | Template for secrets |
| [.env](.env) | ⚠️ NEVER commit this file |
| [config.py](config.py) | Environment-based config |
| [routes.py](routes.py) | Input validation |
| [business_logic.py](business_logic.py) | Data validation |
| [ai_service.py](ai_service.py) | Response validation |

---

## 🚀 Deployment Files

For deployment, check:
- [README.md#-deployment](README.md#-deployment)
- [ARCHITECTURE.md](ARCHITECTURE.md)
- [config.py](config.py) - Production config available
- [requirements.txt](requirements.txt) - All dependencies listed

---

## 📊 API Quick Reference

### Category Generation
- **Endpoint**: POST /api/categories/generate
- **Input**: product_name, product_description
- **Output**: primary_category, sub_category, seo_tags, sustainability_filters

### Impact Reporting
- **Endpoint**: POST /api/impact/generate
- **Input**: order_id, product_name, quantity
- **Output**: plastic_saved_kg, carbon_avoided_kg, impact_statement

### History
- **Categories**: GET /api/categories/history?page=1&limit=10
- **Reports**: GET /api/impact/history?page=1&limit=10

See [README.md#-api-endpoints](README.md#-api-endpoints) for full details.

---

## 🎓 Learning Path

1. **Understand the System**: Read [COMPLETION_SUMMARY.md](COMPLETION_SUMMARY.md)
2. **Get It Running**: Follow [QUICKSTART.md](QUICKSTART.md)
3. **Explore the Code**: Read [app.py](app.py), then [config.py](config.py)
4. **Understand Database**: Read [models.py](models.py)
5. **Understand AI**: Read [ai_service.py](ai_service.py)
6. **Understand Business Logic**: Read [business_logic.py](business_logic.py)
7. **Understand API**: Read [routes.py](routes.py)
8. **Explore Frontend**: Review HTML in templates/ and JavaScript in static/js/
9. **Deep Dive**: Read [ARCHITECTURE.md](ARCHITECTURE.md)

---

## ❓ FAQ & Common Questions

### Q: Where do I add my OpenAI API key?
**A**: Create a `.env` file (copy from `.env.example`) and add:
```
OPENAI_API_KEY=sk-your-key-here
```

### Q: How do I run the application?
**A**: 
```bash
python app.py
# Visit http://localhost:5000
```

### Q: How do I verify installation is correct?
**A**:
```bash
python test_setup.py
```

### Q: Where is the database?
**A**: Created automatically as `sustainability_commerce.db` in the project root on first run.

### Q: How do I see AI logs?
**A**: Check the `sustainability_commerce.db` database, `PromptLog` table.

### Q: Can I deploy this to production?
**A**: Yes! See [README.md#-deployment](README.md#-deployment) section.

### Q: How do I customize categories?
**A**: Edit `config.py`, updating the `PRIMARY_CATEGORIES` list.

### Q: Can I change the impact calculation formulas?
**A**: Yes! Edit `config.py`:
```python
PLASTIC_SAVED_PER_UNIT_KG = 0.15  # Change this
CARBON_AVOIDED_PER_UNIT_KG = 0.85  # Change this
```

---

## 🆘 Need Help?

1. **Installation Issues**: See [README.md#-troubleshooting](README.md#-troubleshooting)
2. **API Issues**: See [README.md#-api-endpoints](README.md#-api-endpoints)
3. **Architecture Questions**: Read [ARCHITECTURE.md](ARCHITECTURE.md)
4. **Code Questions**: Check docstrings in Python files and comments
5. **Setup Issues**: Run `python test_setup.py` for diagnostics

---

## ✨ Quick Navigation

| Goal | File to Read |
|------|-------------|
| Get started quickly | [QUICKSTART.md](QUICKSTART.md) |
| Understand components | [ARCHITECTURE.md](ARCHITECTURE.md) |
| Use the API | [README.md](README.md) |
| Customize the system | [config.py](config.py) |
| Understand business logic | [business_logic.py](business_logic.py) |
| Understand AI | [ai_service.py](ai_service.py) |
| Debug issues | [test_setup.py](test_setup.py) + [README.md#-troubleshooting](README.md#-troubleshooting) |

---

🎉 **Ready to get started?** Open [QUICKSTART.md](QUICKSTART.md) and follow the 5-minute setup!

Happy coding! 🚀 🌱
