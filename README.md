# AI-Powered Sustainability Commerce System

A full-stack e-commerce system leveraging artificial intelligence to automatically categorize sustainable products and track environmental impact. Built with Flask backend, SQLite database, and vanilla JavaScript frontend following clean architecture principles.

## 🌱 Features

### 1. **AI Auto-Category and Tag Generator**
- **Intelligent Product Categorization**: Uses OpenAI GPT-3.5-turbo to assign products to predefined primary categories
- **Sub-Category Suggestions**: AI recommends specific subcategories within primary categories
- **SEO Tag Generation**: Automatically generates 5-10 SEO-optimized tags for improved searchability
- **Sustainability Filter Recommendations**: Suggests relevant sustainability attributes (plastic-free, compostable, vegan, recycled, etc.)
- **Structured JSON Output**: Returns clean, validated JSON responses
- **Database Storage**: Saves categorization results with full audit trails
- **Prompt Logging**: Logs all prompts and AI responses for debugging and evaluation

### 2. **AI Impact Reporting Generator**
- **Automatic Impact Calculation**: Computes environmental impact based on order quantities using scientific formulas
- **Plastic Saved Estimation**: Calculates estimated plastic saved (kg) per order
- **Carbon Emissions Avoided**: Determines CO2 equivalents avoided
- **AI-Generated Impact Narratives**: Creates human-readable, inspiring sustainability statements
- **Historical Tracking**: Stores all reports with order data for analytics
- **Database Integration**: Full persistence with comprehensive report details

## 🏗️ System Architecture

### Clean Architecture Layers

```
┌─────────────────────────────────────────────────────┐
│          Presentation Layer (Frontend)              │
│    HTML/CSS/JavaScript Dashboard & Forms            │
└──────────────────┬──────────────────────────────────┘
                   │ HTTP/JSON
┌──────────────────▼──────────────────────────────────┐
│          API Layer (Flask Routes)                   │
│    Request validation, response structuring          │
└──────────────────┬──────────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────────┐
│      Business Logic Layer                           │
│  CategoryGenerator & ImpactReporter classes          │
│  - Orchestration                                     │
│  - Validation & error handling                       │
│  - Database interactions                             │
└──────────────────┬──────────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────────┐
│         AI Service Layer                            │
│  - OpenAI API integration                           │
│  - Prompt engineering                               │
│  - Response validation                              │
└──────────────────┬──────────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────────┐
│      Data & Model Layer                             │
│  SQLAlchemy ORM Models & Database                   │
└─────────────────────────────────────────────────────┘
```

### Key Components

**Backend Structure:**
- `app.py` - Flask application factory and initialization
- `config.py` - Configuration management with environment variables
- `models.py` - SQLAlchemy database models (ProductCategory, SustainabilityReport, PromptLog)
- `ai_service.py` - AI service layer for OpenAI API interactions
- `business_logic.py` - Business logic layer with CategoryGenerator and ImpactReporter classes
- `routes.py` - API endpoints and web routes

**Frontend Structure:**
- `templates/index.html` - Dashboard home page
- `templates/categories.html` - Category generator module
- `templates/impact.html` - Impact reporter module
- `static/css/style.css` - Responsive styling
- `static/js/categories.js` - Category module logic
- `static/js/impact.js` - Impact module logic

## 🗄️ Database Schema

### ProductCategory Model
```
- id: Primary Key
- product_name: String
- product_description: Text
- primary_category: String (from predefined list)
- sub_category: String
- seo_tags: JSON (list of 5-10 tags)
- sustainability_filters: JSON (list of filters)
- prompt_used: Text (for audit trail)
- ai_response: JSON (raw AI response)
- created_at: DateTime
- updated_at: DateTime
```

### SustainabilityReport Model
```
- id: Primary Key
- order_id: String (unique)
- product_name: String
- quantity: Integer
- plastic_saved_kg: Float
- carbon_avoided_kg: Float
- impact_statement: Text
- report_data: JSON (detailed calculations)
- created_at: DateTime
- updated_at: DateTime
```

### PromptLog Model
```
- id: Primary Key
- module: String ('category_generator' or 'impact_reporter')
- prompt: Text (full prompt sent to AI)
- response: Text (response from AI)
- status: String ('success' or 'error')
- error_message: Text (if applicable)
- created_at: DateTime
```

## 📋 API Endpoints

### Category Generation
- **POST** `/api/categories/generate`
  - Request: `{ "product_name": "..."", "product_description": "..." }`
  - Response: `{ "success": true, "primary_category": "...", "sub_category": "...", "seo_tags": [...], "sustainability_filters": [...] }`

- **GET** `/api/categories/history?page=1&limit=10`
  - Response: Paginated list of categorized products

### Impact Reporting
- **POST** `/api/impact/generate`
  - Request: `{ "order_id": "...", "product_name": "...", "quantity": 5 }`
  - Response: `{ "success": true, "plastic_saved_kg": 0.75, "carbon_avoided_kg": 4.25, "impact_statement": "..." }`

- **GET** `/api/impact/report/<id>`
  - Response: Specific report details

- **GET** `/api/impact/history?page=1&limit=10`
  - Response: Paginated list of impact reports

- **GET** `/api/health`
  - Response: Health check status

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- OpenAI API key
- Windows, macOS, or Linux

### Installation Steps

#### 1. Clone or Extract the Project
```bash
cd c:\Users\ASUS\OneDrive\Desktop\Rayeva
```

#### 2. Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

#### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

#### 4. Configure Environment Variables
```bash
# Copy the example environment file
copy .env.example .env

# Edit .env with your configuration
# Windows: notepad .env
# macOS/Linux: nano .env
```

Edit `.env` and add your OpenAI API key:
```
OPENAI_API_KEY=sk-your-openai-api-key-here
FLASK_ENV=development
FLASK_DEBUG=True
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///sustainability_commerce.db
```

#### 5. Initialize Database
```bash
# The database is automatically initialized on first run
# But you can also manually initialize it:
python -c "from app import create_app; app = create_app(); app.app_context().push()"
```

#### 6. Run the Application
```bash
python app.py
```

The application will start on `http://localhost:5000`

## 🎯 How to Use

### Category Generator Module

1. **Navigate to Category Generator**: Click "Category Generator" in the navigation
2. **Enter Product Details**:
   - Product Name: "Bamboo Toothbrush"
   - Description: "Eco-friendly toothbrush made from sustainable bamboo with biodegradable bristles..."
3. **Click "Generate Categories & Tags"**
4. **View Results**:
   - Primary Category (e.g., "Home & Living")
   - Sub-Category (e.g., "Oral Care")
   - SEO Tags (e.g., "bamboo", "eco-friendly", "sustainable", ...)
   - Sustainability Filters (e.g., "plastic-free", "biodegradable")

### Impact Reporter Module

1. **Navigate to Impact Reporter**: Click "Impact Reporter" in the navigation
2. **Enter Order Details**:
   - Order ID: "ORD-20240304-001"
   - Product Name: "Reusable Water Bottle"
   - Quantity: 5
3. **Click "Generate Impact Report"**
4. **View Results**:
   - Plastic Saved: 0.75 kg
   - Carbon Avoided: 4.25 kg CO2
   - Impact Statement: AI-generated inspiring narrative

## 🤖 Prompt Design & AI Engineering

### Category Generation Prompt

The system uses a carefully engineered prompt that:
1. **Provides Context**: Explains the task clearly
2. **Sets Constraints**: Limits primary categories to predefined list
3. **Specifies Output Format**: Requires valid JSON response
4. **Guides Quality**: Includes requirements for tag count and filter selection
5. **Enables Validation**: Response structure is validated against schema

Example prompt structure:
```
Analyze the following product and provide structured categorization...
Available Primary Categories: [list]
Available Sustainability Filters: [list]
Respond ONLY with valid JSON...
Requirements:
- Ensure exactly 8 SEO tags (between 5-10)
- Select only sustainability filters from the provided list
- Tags should be optimized for search engines
```

### Impact Statement Prompt

The system uses a creative prompt that:
1. **Establishes Tone**: "Create an inspiring and engaging statement"
2. **Provides Data**: Includes specific environmental metrics
3. **Guides Output**: Specifies length, style, and tone
4. **Enables Context**: Uses comparisons and concrete examples
5. **Sets Guidelines**: Avoids jargon and emphasizes motivation

Example: "Create an inspiring sustainability impact statement... equivalent to X plastic bottles... Keep it between 2-3 sentences... Make it motivational..."

## 🔍 Logging and Debugging

All prompts and responses are logged to the database (PromptLog table) for:
- **Debugging**: Understand why AI chose specific categories
- **Evaluation**: Analyze AI response quality and accuracy
- **Improvements**: Identify patterns in successful vs. failed categorizations
- **Audit Trail**: Complete record of all AI interactions

Access logs via:
```python
from models import PromptLog
logs = PromptLog.query.all()
```

## 📊 Impact Calculation Formulas

The system uses the following formulas for impact calculation:

```
Plastic Saved (kg) = Quantity × 0.15 kg/unit
Carbon Avoided (kg CO2) = Quantity × 0.85 kg CO2/unit
```

These values are configurable in `config.py`:
- `PLASTIC_SAVED_PER_UNIT_KG = 0.15`
- `CARBON_AVOIDED_PER_UNIT_KG = 0.85`

## 🔒 Environment-Based Configuration

All sensitive configuration is managed via environment variables:

```
OPENAI_API_KEY          - Your OpenAI API key
FLASK_ENV               - Environment (development/production/testing)
FLASK_DEBUG             - Enable/disable debug mode
SECRET_KEY              - Flask session secret
DATABASE_URL            - Database connection string
LOG_LEVEL               - Logging verbosity
```

## ⚙️ Configuration Details

Edit `config.py` to customize:

```python
# Primary Categories
PRIMARY_CATEGORIES = [
    'Fashion & Apparel',
    'Home & Living',
    'Beauty & Personal Care',
    'Food & Beverages',
    'Electronics & Tech',
    'Sports & Outdoors',
    'Books & Media',
    'Toys & Games',
    'Pet Supplies',
    'Home Improvement'
]

# Sustainability Filters
SUSTAINABILITY_FILTERS = [
    'plastic-free',
    'compostable',
    'vegan',
    'recycled',
    'organic',
    'fair-trade',
    'cruelty-free',
    'biodegradable'
]

# Impact Calculation Constants
PLASTIC_SAVED_PER_UNIT_KG = 0.15
CARBON_AVOIDED_PER_UNIT_KG = 0.85
```

## 🧪 Testing the System

### Test Curl Commands

#### Category Generation
```bash
curl -X POST http://localhost:5000/api/categories/generate \
  -H "Content-Type: application/json" \
  -d '{
    "product_name": "Recycled Cotton T-Shirt",
    "product_description": "Comfortable sustainable t-shirt made from 100% recycled cotton. Eco-friendly dye process with minimal water usage."
  }'
```

#### Impact Report Generation
```bash
curl -X POST http://localhost:5000/api/impact/generate \
  -H "Content-Type: application/json" \
  -d '{
    "order_id": "ORD-2024-001",
    "product_name": "Recycled Cotton T-Shirt",
    "quantity": 10
  }'
```

#### Get History
```bash
curl http://localhost:5000/api/categories/history?page=1&limit=5
curl http://localhost:5000/api/impact/history?page=1&limit=5
```

## 📁 Project File Structure

```
Rayeva/
├── app.py                          # Flask app factory
├── config.py                       # Configuration management
├── models.py                       # Database models
├── ai_service.py                   # AI service layer
├── business_logic.py               # Business logic layer
├── routes.py                       # API and web routes
├── requirements.txt                # Python dependencies
├── .env.example                    # Example environment variables
├── .env                            # Actual environment variables (create this)
├── sustainability_commerce.db      # SQLite database (auto-created)
├── templates/
│   ├── index.html                  # Dashboard home
│   ├── categories.html             # Category generator UI
│   └── impact.html                 # Impact reporter UI
├── static/
│   ├── css/
│   │   └── style.css               # Responsive styling
│   └── js/
│       ├── categories.js           # Category module JavaScript
│       └── impact.js               # Impact module JavaScript
└── README.md                       # This file
```

## 🛠️ Development Notes

### Error Handling
- All endpoints implement comprehensive error handling
- Validation occurs at both API and business logic layers
- Structured error responses with clear messages

### Database Transactions
- All database operations use Flask-SQLAlchemy transactions
- Automatic rollback on errors
- Committed only on successful processing

### Logging
- Configurable logging levels
- Logs to both console and PromptLog table
- Includes timestamps and severity levels

### Security Considerations
- Environment variable for API keys (never hardcoded)
- CSRF protection ready (can be enabled in routes)
- Input validation on all endpoints
- SQL injection prevention via ORM

## 🚨 Troubleshooting

### Issue: "OPENAI_API_KEY not configured"
**Solution**: Ensure `.env` file exists and contains your OpenAI API key
```bash
echo OPENAI_API_KEY=sk-your-key-here >> .env
```

### Issue: Database locks or "locked database"
**Solution**: Delete the database file and restart (data loss but clean state)
```bash
rm sustainability_commerce.db
python app.py
```

### Issue: "ModuleNotFoundError: No module named 'openai'"
**Solution**: Reinstall dependencies
```bash
pip install -r requirements.txt --force-reinstall
```

### Issue: Port 5000 already in use
**Solution**: Change port in app.py or kill the process using port 5000

### Issue: AI responses not valid JSON
**Solution**: Check OpenAI API status and account quota

## 🚀 Deployment

### Production Checklist
- [ ] Set `FLASK_ENV=production` in `.env`
- [ ] Set `FLASK_DEBUG=False`
- [ ] Generate strong `SECRET_KEY`
- [ ] Use production database (PostgreSQL recommended)
- [ ] Enable HTTPS/SSL
- [ ] Set up proper logging
- [ ] Monitor API usage and costs
- [ ] Configure CORS if needed
- [ ] Set up database backups

### Heroku Deployment Example
```bash
# Create requirements.txt (already exists)
pip freeze > requirements.txt

# Create Procfile
echo "web: python app.py" > Procfile

# Initialize git and deploy
git init
git add .
git commit -m "Initial commit"
heroku create your-app-name
heroku config:set OPENAI_API_KEY=sk-...
git push heroku main
```

## 📚 Technologies Used

- **Backend**: Python 3, Flask 3.0, Flask-SQLAlchemy 3.1
- **Database**: SQLite (development), PostgreSQL (production ready)
- **AI**: OpenAI GPT-3.5-turbo API
- **Frontend**: HTML5, CSS3, Vanilla JavaScript (no dependencies)
- **ORM**: SQLAlchemy for database abstraction
- **Environment**: python-dotenv for config management

## 🤝 Contributing

1. Create feature branches
2. Add tests for new functionality
3. Update documentation
4. Submit pull requests with clear descriptions

## 📝 License

MIT License - Feel free to use this project for personal or commercial purposes.

## 🎓 Learning Resources

- Flask Documentation: https://flask.palletsprojects.com/
- SQLAlchemy ORM: https://docs.sqlalchemy.org/
- OpenAI API: https://platform.openai.com/docs/
- Clean Architecture: https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html

## 🌟 Future Enhancements

- [ ] User authentication and multi-tenant support
- [ ] Advanced analytics dashboard with charts
- [ ] Batch processing for bulk categorization
- [ ] Integration with e-commerce platforms (Shopify, WooCommerce)
- [ ] Machine learning model for faster categorization
- [ ] Real-time notification system
- [ ] Mobile application
- [ ] Advanced caching with Redis
- [ ] WebSocket support for real-time updates
- [ ] GraphQL API option

## 📞 Support

For issues, questions, or suggestions:
1. Check the troubleshooting section
2. Review logs in the PromptLog table
3. Check OpenAI API status
4. Verify environment configuration

---

Built with ❤️ for a more sustainable future.
