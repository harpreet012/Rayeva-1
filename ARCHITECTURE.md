# System Architecture Documentation

## 🏗️ High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         USER INTERFACE LAYER                             │
│                     (Responsive HTML/CSS/JavaScript)                     │
│                                                                           │
│  ┌──────────────────────────────┐  ┌──────────────────────────────────┐ │
│  │  Category Generator Module   │  │  Impact Reporter Module          │ │
│  │  - Product categorization    │  │  - Impact calculations           │ │
│  │  - SEO tag generation        │  │  - AI narratives                 │ │
│  │  - Sustainability filters    │  │  - Report viewing                │ │
│  └──────────────────────────────┘  └──────────────────────────────────┘ │
└────────────────┬──────────────────────────────────────────┬──────────────┘
                 │ HTTP/JSON Requests & Responses           │
┌────────────────▼──────────────────────────────────────────▼──────────────┐
│                          API ROUTE LAYER (Flask)                         │
│                                                                           │
│  POST   /api/categories/generate         → Generate categories & tags   │
│  GET    /api/categories/history          → Retrieve history (paginated) │
│  POST   /api/impact/generate             → Generate impact report      │
│  GET    /api/impact/report/<id>          → Get specific report         │
│  GET    /api/impact/history              → Retrieve history            │
│  GET    /api/health                      → Health check               │
│  GET    /                                → Dashboard                   │
│  GET    /categories                      → Category module page       │
│  GET    /impact                          → Impact module page         │
└────────────────┬──────────────────────────────────────────┬──────────────┘
                 │                                           │
┌────────────────▼──────────────────────────────────────────▼──────────────┐
│                    BUSINESS LOGIC LAYER                                  │
│                                                                           │
│  ┌─────────────────────────────┐      ┌──────────────────────────────┐ │
│  │  CategoryGenerator Class    │      │  ImpactReporter Class        │ │
│  │  ─────────────────────────  │      │  ──────────────────────────  │ │
│  │  Methods:                   │      │  Methods:                    │ │
│  │  • process_product()        │      │  • generate_report()         │ │
│  │  • get_product_history()    │      │  • get_report()              │ │
│  │  • Input validation         │      │  • get_report_history()      │ │
│  │  • Error handling           │      │  • Impact calculations       │ │
│  │  • Logging                  │      │  • Error handling            │ │
│  │                             │      │  • Logging                   │ │
│  └─────────────────────────────┘      └──────────────────────────────┘ │
└────────────────┬──────────────────────────────────────────┬──────────────┘
                 │                                           │
┌────────────────▼──────────────────────────────────────────▼──────────────┐
│                      AI SERVICE LAYER                                    │
│                                                                           │
│  ┌──────────────────────────────────────────────────────────────────┐   │
│  │              AIService Class                                     │   │
│  │  ────────────────────────────────────────────────────────────── │   │
│  │  • generate_categories_and_tags()                               │   │
│  │    - Validates inputs                                           │   │
│  │    - Creates engineered prompt                                  │   │
│  │    - Calls OpenAI API (GPT-3.5-turbo)                          │   │
│  │    - Parses and validates JSON response                        │   │
│  │    - Structures output                                          │   │
│  │                                                                  │   │
│  │  • generate_impact_statement()                                  │   │
│  │    - Creates impact prompt                                      │   │
│  │    - Calls OpenAI API for narrative                            │   │
│  │    - Returns human-readable statement                          │   │
│  │                                                                  │   │
│  │  • _validate_and_structure_response()                          │   │
│  │    - Ensures required fields                                    │   │
│  │    - Validates categories and filters                          │   │
│  │    - Limits/pads SEO tags                                      │   │
│  │                                                                  │   │
│  │  Configuration:                                                 │   │
│  │  • Primary Categories (10 predefined)                          │   │
│  │  • Sustainability Filters (8 predefined)                       │   │
│  │  • OpenAI Model: gpt-3.5-turbo                                │   │
│  │  • Temperature: 0.7 (categories), 0.8 (impact)                │   │
│  └──────────────────────────────────────────────────────────────────┘   │
└────────────────┬──────────────────────────────────────────┬──────────────┘
                 │ OpenAI API Calls                          │
┌────────────────▼──────────────────────────────────────────▼──────────────┐
│                    EXTERNAL SERVICES                                     │
│                                                                           │
│  🔌 OpenAI API (gpt-3.5-turbo)                                          │
│     - Processes engineered prompts                                       │
│     - Returns structured JSON responses                                  │
│     - Handles errors via APIError exception                             │
└────────────────┬──────────────────────────────────────────┬──────────────┘
                 │                                           │
┌────────────────▼──────────────────────────────────────────▼──────────────┐
│                    PERSISTENCE LAYER                                     │
│                    (SQLAlchemy ORM & SQLite)                            │
│                                                                           │
│  ┌─────────────────────────────┐      ┌──────────────────────────────┐ │
│  │  ProductCategory Table      │      │  SustainabilityReport Table  │ │
│  │  ───────────────────────    │      │  ──────────────────────────  │ │
│  │  • id (PK)                  │      │  • id (PK)                   │ │
│  │  • product_name             │      │  • order_id (unique)         │ │
│  │  • product_description      │      │  • product_name              │ │
│  │  • primary_category         │      │  • quantity                  │ │
│  │  • sub_category             │      │  • plastic_saved_kg          │ │
│  │  • seo_tags (JSON)          │      │  • carbon_avoided_kg         │ │
│  │  • sustainability_filters   │      │  • impact_statement          │ │
│  │  • prompt_used (audit)      │      │  • report_data (JSON)        │ │
│  │  • ai_response (JSON)       │      │  • created_at, updated_at    │ │
│  │  • created_at, updated_at   │      │                              │ │
│  └─────────────────────────────┘      └──────────────────────────────┘ │
│                                                                           │
│  ┌──────────────────────────────────────────────────────────────────┐   │
│  │  PromptLog Table (Debugging & Evaluation)                        │   │
│  │  ──────────────────────────────────────────────────────────────  │   │
│  │  • id (PK)                                                        │   │
│  │  • module ('category_generator' or 'impact_reporter')            │   │
│  │  • prompt (complete prompt sent to AI)                           │   │
│  │  • response (complete response from AI)                          │   │
│  │  • status ('success' or 'error')                                 │   │
│  │  • error_message (if applicable)                                 │   │
│  │  • created_at                                                     │   │
│  └──────────────────────────────────────────────────────────────────┘   │
│                                                                           │
│  Database: SQLite (development), PostgreSQL (production)                 │
│  Location: sustainability_commerce.db (auto-created)                     │
└─────────────────────────────────────────────────────────────────────────┘
```

## 📊 Data Flow Diagrams

### Category Generation Flow

```
┌─────────────────┐
│  User Input     │
│ • Product Name  │
│ • Description   │
└────────┬────────┘
         │
         ▼
┌─────────────────────────────────────┐
│  Frontend (categories.html/js)      │
│  • Form validation                  │
│  • POST to /api/categories/generate │
└────────┬────────────────────────────┘
         │ JSON Request
         ▼
┌─────────────────────────────────────────────┐
│  API Route: generate_categories()           │
│  • Validate JSON                            │
│  • Extract product_name & description       │
│  • Input validation                         │
└────────┬────────────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────────────────────────────┐
│  CategoryGenerator.process_product()                        │
│  • Input validation                                         │
│  • Call ai_service.generate_categories_and_tags()          │
│  • Log prompt/response                                      │
│  • Save to ProductCategory table                           │
└────────┬────────────────────────────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────────────────────────────┐
│  AIService.generate_categories_and_tags()                   │
│  • Create detailed prompt                                   │
│  • Call OpenAI API                                         │
│  • Parse JSON response                                      │
│  • Validate & structure response                           │
│  • Return structured data                                  │
└────────┬────────────────────────────────────────────────────┘
         │
         ▼
┌─────────────────────────────────┐
│  OpenAI API                     │
│  (gpt-3.5-turbo)               │
│  Returns JSON with:             │
│  • primary_category             │
│  • sub_category                 │
│  • seo_tags (array)             │
│  • sustainability_filters       │
└────────┬────────────────────────┘
         │
         ▼
┌─────────────────────────────────────────────────────────────┐
│  Save to Database                                          │
│  • ProductCategory record created                          │
│  • PromptLog record created (audit trail)                 │
└────────┬────────────────────────────────────────────────────┘
         │
         ▼
┌─────────────────────────────────┐
│  Return to Frontend             │
│  • Success response with data   │
│  • Update UI with results       │
└─────────────────────────────────┘
```

### Impact Report Generation Flow

```
┌─────────────────┐
│  User Input     │
│ • Order ID      │
│ • Product Name  │
│ • Quantity      │
└────────┬────────┘
         │
         ▼
┌─────────────────────────────────────┐
│  Frontend (impact.html/js)          │
│  • Form validation                  │
│  • POST to /api/impact/generate     │
└────────┬────────────────────────────┘
         │ JSON Request
         ▼
┌─────────────────────────────────────────────┐
│  API Route: generate_impact_report()        │
│  • Validate JSON                            │
│  • Extract order_id, product_name, quantity │
│  • Input validation                         │
└────────┬────────────────────────────────────┘
         │
         ▼
┌──────────────────────────────────────────────────────────┐
│  ImpactReporter.generate_report()                        │
│  • Input validation                                      │
│  • Check for duplicate order_id                         │
│  • Calculate: plastic_saved_kg = quantity * 0.15        │
│  • Calculate: carbon_avoided_kg = quantity * 0.85       │
│  • Call ai_service.generate_impact_statement()          │
│  • Log prompt/response                                   │
│  • Save to SustainabilityReport table                   │
└────────┬────────────────────────────────────────────────┘
         │
         ▼
┌────────────────────────────────────────────┐
│  AIService.generate_impact_statement()     │
│  • Create impact prompt with metrics       │
│  • Call OpenAI API                         │
│  • Return human-readable narrative         │
└────────┬───────────────────────────────────┘
         │
         ▼
┌──────────────────────────────────────────┐
│  OpenAI API                              │
│  (gpt-3.5-turbo)                        │
│  Returns: Impact narrative string        │
│  (2-3 sentences, inspiring tone)         │
└────────┬─────────────────────────────────┘
         │
         ▼
┌──────────────────────────────────────────────────────────┐
│  Save to Database                                       │
│  • SustainabilityReport record created                  │
│  • PromptLog record created (audit trail)              │
└────────┬───────────────────────────────────────────────┘
         │
         ▼
┌────────────────────────────────────────┐
│  Return to Frontend                    │
│  • Success response with all metrics   │
│  • Display in UI with visualizations   │
└────────────────────────────────────────┘
```

## 🔐 Security & Error Handling

### Input Validation Layers

```
User Input (Frontend)
    ↓
Frontend Validation (JavaScript)
    ├─ Check for empty fields
    ├─ Type validation
    └─ Length validation
    ↓
HTTP Request
    ↓
API Route Validation (Flask)
    ├─ Check Content-Type
    ├─ Parse JSON
    ├─ Required field validation
    └─ Type checking
    ↓
Business Logic Validation
    ├─ Trim whitespace
    ├─ Length checks
    ├─ Format validation
    └─ Duplicate checking
    ↓
AI Service Validation
    ├─ Response parsing
    ├─ Schema validation
    ├─ Constraint checking
    └─ Fallback values
    ↓
Database Operations
    └─ SQLAlchemy transaction safety
```

### Error Handling Strategy

```
Try Block (Operation)
    ├─ Input validation errors → BusinessLogicError
    ├─ AI service errors → AIServiceError → BusinessLogicError
    ├─ Database errors → Exception → BusinessLogicError
    └─ Unexpected errors → Exception → BusinessLogicError

Catch Block (Error Handler)
    ├─ Log error with context
    ├─ Log to PromptLog table
    ├─ Return JSON error response
    └─ Set appropriate HTTP status

Error Response Format:
    {
        "success": false,
        "error": "Human-readable error message"
    }

HTTP Status Codes:
    400 → Bad request (validation failed)
    404 → Not found (resource doesn't exist)
    422 → Unprocessable entity (business logic error)
    500 → Server error (unexpected error)
```

## 🔧 Configuration Architecture

```
Environment Variables (.env)
    ├─ OPENAI_API_KEY (sensitive)
    ├─ FLASK_ENV (development/production/testing)
    ├─ FLASK_DEBUG (True/False)
    ├─ SECRET_KEY (Flask sessions)
    ├─ DATABASE_URL (database connection)
    └─ LOG_LEVEL (logging verbosity)
    
        ↓ Loaded by dotenv
        
config.py (Config Classes)
    ├─ Config (base config)
    ├─ DevelopmentConfig
    ├─ ProductionConfig
    └─ TestingConfig
    
        ├─ API Configuration
        │  └─ OPENAI_MODEL = 'gpt-3.5-turbo'
        │
        ├─ Database Configuration
        │  └─ SQLALCHEMY_DATABASE_URI
        │
        ├─ Predefined Lists
        │  ├─ PRIMARY_CATEGORIES (10 items)
        │  └─ SUSTAINABILITY_FILTERS (8 items)
        │
        └─ Impact Calculations
           ├─ PLASTIC_SAVED_PER_UNIT_KG = 0.15
           └─ CARBON_AVOIDED_PER_UNIT_KG = 0.85
    
        ↓ Used throughout app
        
Application Components
    ├─ Flask app configuration
    ├─ AI Service initialization
    ├─ Database connection
    └─ Business logic parameters
```

## 📈 Scaling Considerations

### Database Optimization
- Add indexes on frequently queried columns (order_id, product_name)
- Consider PostgreSQL for production
- Implement connection pooling
- Set up automated backups

### API Optimization
- Implement caching (Redis) for category suggestions
- Rate limiting on API endpoints
- Pagination for history endpoints
- Async processing for AI calls

### AI Service Optimization
- Batch processing for multiple products
- Caching for identical products
- Fallback prompts for API failures
- Token usage monitoring

## 📝 Logging Strategy

### What Gets Logged

1. **PromptLog Table**: All AI interactions
   - Complete prompts sent
   - Complete responses received
   - Success/failure status
   - Error messages

2. **Application Logs**: Python logging
   - Module: ai_service.py, business_logic.py, routes.py, app.py
   - Levels: INFO, WARNING, ERROR
   - Format: timestamp - module - level - message

3. **Flask Request Logs**: HTTP requests
   - Method, path, status code
   - Request/response times
   - Errors

### Log Analysis Use Cases

- **Debugging**: Understand why categorization failed
- **Evaluation**: Analyze AI quality and patterns
- **Monitoring**: Track system health and performance
- **Compliance**: Maintain audit trail of all operations
- **Optimization**: Identify improvement opportunities

---

This architecture ensures:
✅ Clear separation of concerns
✅ Easy testing and maintenance
✅ Scalability for growth
✅ Security through validation
✅ Observability through logging
