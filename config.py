import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Config:
    """Base configuration"""
    FLASK_ENV = os.getenv('FLASK_ENV', 'development')
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key')
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL', 'sqlite:///sustainability_commerce.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # OpenAI Configuration
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
    OPENAI_MODEL = 'gpt-3.5-turbo'
    
    # Predefined Categories for AI Generation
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
    PLASTIC_SAVED_PER_UNIT_KG = 0.15  # kg per unit
    CARBON_AVOIDED_PER_UNIT_KG = 0.85  # kg CO2 per unit


class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    TESTING = False


class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    TESTING = False


class TestingConfig(Config):
    """Testing configuration"""
    DEBUG = True
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'


# Configuration dictionary
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}


def get_config():
    """Get configuration based on environment"""
    env = os.getenv('FLASK_ENV', 'development')
    return config.get(env, config['default'])()
