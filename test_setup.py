"""
Quick test script to verify the system is working correctly
Run this after setup to ensure everything is configured properly
"""

import os
import sys
from pathlib import Path

def check_environment():
    """Check if all environment variables are configured"""
    print("🔍 Checking environment configuration...")
    
    env_file = Path('.env')
    if not env_file.exists():
        print("❌ .env file not found. Create one using: copy .env.example .env")
        return False
    
    from dotenv import load_dotenv
    load_dotenv()
    
    required_vars = ['OPENAI_API_KEY', 'SECRET_KEY', 'DATABASE_URL']
    missing = []
    
    for var in required_vars:
        value = os.getenv(var)
        if not value or value == 'your_openai_api_key_here':
            missing.append(var)
            print(f"❌ {var} is not configured")
        else:
            # Mask sensitive values
            display_value = value[:10] + '...' if len(value) > 10 else value
            print(f"✅ {var} is configured")
    
    return len(missing) == 0


def check_dependencies():
    """Check if all required packages are installed"""
    print("\n🔍 Checking dependencies...")
    
    required_packages = {
        'flask': 'Flask',
        'flask_sqlalchemy': 'Flask-SQLAlchemy',
        'dotenv': 'python-dotenv',
        'openai': 'OpenAI',
    }
    
    all_installed = True
    for module, name in required_packages.items():
        try:
            __import__(module)
            print(f"✅ {name} is installed")
        except ImportError:
            print(f"❌ {name} is NOT installed")
            print(f"   Run: pip install -r requirements.txt")
            all_installed = False
    
    return all_installed


def check_database():
    """Check if database can be initialized"""
    print("\n🔍 Checking database...")
    
    try:
        from app import create_app
        with create_app().app_context():
            from models import db
            db.create_all()
            print("✅ Database initialized successfully")
            
            # Check if tables exist
            from models import ProductCategory, SustainabilityReport, PromptLog
            print("✅ All tables are accessible")
            return True
    except Exception as e:
        print(f"❌ Database error: {str(e)}")
        return False


def check_ai_service():
    """Check if AI service can be initialized"""
    print("\n🔍 Checking AI service...")
    
    try:
        from ai_service import AIService
        ai_service = AIService()
        print("✅ AI service initialized successfully")
        print(f"   Using model: {ai_service.model}")
        print(f"   Available categories: {len(ai_service.categories)}")
        print(f"   Available filters: {len(ai_service.sustainability_filters)}")
        return True
    except Exception as e:
        print(f"❌ AI service error: {str(e)}")
        return False


def check_flask_routes():
    """Check if Flask routes are properly configured"""
    print("\n🔍 Checking Flask routes...")
    
    try:
        from app import create_app
        app = create_app()
        
        # Get all routes
        routes = []
        for rule in app.url_map.iter_rules():
            routes.append(f"{rule.rule} [{', '.join(rule.methods - {'HEAD', 'OPTIONS'})}]")
        
        print(f"✅ Found {len(routes)} routes")
        print("\nKey endpoints:")
        for route in sorted(routes):
            if 'api' in route or '/' == route.split()[0]:
                print(f"   {route}")
        
        return True
    except Exception as e:
        print(f"❌ Route error: {str(e)}")
        return False


def run_full_test():
    """Run the full test
    """
    print("=" * 60)
    print("🌱 Sustainability Commerce System - Setup Verification")
    print("=" * 60)
    
    checks = [
        ("Environment Configuration", check_environment),
        ("Dependencies", check_dependencies),
        ("Database", check_database),
        ("AI Service", check_ai_service),
        ("Flask Routes", check_flask_routes),
    ]
    
    results = []
    for name, check_func in checks:
        try:
            result = check_func()
            results.append((name, result))
        except Exception as e:
            print(f"\n❌ Error checking {name}: {str(e)}")
            results.append((name, False))
    
    # Summary
    print("\n" + "=" * 60)
    print("📋 Summary")
    print("=" * 60)
    
    all_passed = True
    for name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status}: {name}")
        if not result:
            all_passed = False
    
    print("=" * 60)
    
    if all_passed:
        print("\n🎉 All checks passed! You're ready to run the application.")
        print("\nStart the app with:")
        print("  python app.py")
        print("\nThen visit: http://localhost:5000")
    else:
        print("\n⚠️  Some checks failed. Please fix the issues above.")
        print("\nCommon fixes:")
        print("  1. Create .env file: copy .env.example .env")
        print("  2. Add OpenAI API key to .env")
        print("  3. Install dependencies: pip install -r requirements.txt")
    
    return all_passed


if __name__ == '__main__':
    success = run_full_test()
    sys.exit(0 if success else 1)
