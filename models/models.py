from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import json

db = SQLAlchemy()


class ProductCategory(db.Model):
    """Model for storing AI-generated product categories and tags"""
    __tablename__ = 'product_categories'
    
    id = db.Column(db.Integer, primary_key=True)
    product_name = db.Column(db.String(255), nullable=False)
    product_description = db.Column(db.Text, nullable=False)
    primary_category = db.Column(db.String(100), nullable=False)
    sub_category = db.Column(db.String(100), nullable=False)
    seo_tags = db.Column(db.JSON, nullable=False)  # List of 5-10 tags
    sustainability_filters = db.Column(db.JSON, nullable=False)  # List of filters
    
    # Prompt and Response Logging
    prompt_used = db.Column(db.Text, nullable=False)
    ai_response = db.Column(db.JSON, nullable=False)
    
    # Metadata
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self):
        """Convert to dictionary for JSON serialization"""
        return {
            'id': self.id,
            'product_name': self.product_name,
            'product_description': self.product_description,
            'primary_category': self.primary_category,
            'sub_category': self.sub_category,
            'seo_tags': self.seo_tags,
            'sustainability_filters': self.sustainability_filters,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }


class SustainabilityReport(db.Model):
    """Model for storing sustainability impact reports"""
    __tablename__ = 'sustainability_reports'
    
    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.String(100), nullable=False, unique=True)
    product_name = db.Column(db.String(255), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    
    # Impact Calculations
    plastic_saved_kg = db.Column(db.Float, nullable=False)
    carbon_avoided_kg = db.Column(db.Float, nullable=False)
    
    # Human-readable impact statement
    impact_statement = db.Column(db.Text, nullable=False)
    
    # Detailed report data
    report_data = db.Column(db.JSON, nullable=False)
    
    # Metadata
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self):
        """Convert to dictionary for JSON serialization"""
        return {
            'id': self.id,
            'order_id': self.order_id,
            'product_name': self.product_name,
            'quantity': self.quantity,
            'plastic_saved_kg': self.plastic_saved_kg,
            'carbon_avoided_kg': self.carbon_avoided_kg,
            'impact_statement': self.impact_statement,
            'report_data': self.report_data,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }


class PromptLog(db.Model):
    """Model for logging all prompts and responses for debugging"""
    __tablename__ = 'prompt_logs'
    
    id = db.Column(db.Integer, primary_key=True)
    module = db.Column(db.String(100), nullable=False)  # 'category_generator' or 'impact_reporter'
    prompt = db.Column(db.Text, nullable=False)
    response = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(20), nullable=False, default='success')  # 'success' or 'error'
    error_message = db.Column(db.Text, nullable=True)
    
    # Metadata
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        """Convert to dictionary for JSON serialization"""
        return {
            'id': self.id,
            'module': self.module,
            'prompt': self.prompt,
            'response': self.response,
            'status': self.status,
            'error_message': self.error_message,
            'created_at': self.created_at.isoformat()
        }
