"""
Business Logic Layer - Handles application business logic
Separates business logic from AI service and database layers
"""

import logging
from typing import Dict, Any
from config import get_config
from models import db, ProductCategory, SustainabilityReport, PromptLog
from services.ai_service import AIService, AIServiceError

# Setup logging
logger = logging.getLogger(__name__)


class BusinessLogicError(Exception):
    """Custom exception for business logic errors"""
    pass


class CategoryGenerator:
    """Business logic for product category and tag generation"""
    
    def __init__(self):
        """Initialize with AI service"""
        try:
            self.ai_service = AIService()
        except AIServiceError as e:
            logger.error(f"Failed to initialize AI service: {str(e)}")
            raise BusinessLogicError(f"AI service initialization failed: {str(e)}")
    
    def process_product(self, product_name: str, product_description: str) -> Dict[str, Any]:
        """
        Process a product and generate categories, tags, and filters
        
        Args:
            product_name: Name of the product
            product_description: Description of the product
            
        Returns:
            Dictionary with generation results and database record ID
        """
        try:
            # Validate inputs
            if not product_name or not product_name.strip():
                raise BusinessLogicError("Product name cannot be empty")
            
            if not product_description or not product_description.strip():
                raise BusinessLogicError("Product description cannot be empty")
            
            product_name = product_name.strip()
            product_description = product_description.strip()
            
            logger.info(f"Processing product: {product_name}")
            
            # Call AI service to generate categories and tags
            ai_result = self.ai_service.generate_categories_and_tags(
                product_name,
                product_description
            )
            
            # Log the prompt and response
            self._log_prompt(
                module='category_generator',
                prompt=ai_result['prompt'],
                response=ai_result['response'],
                status='success'
            )
            
            # Save to database
            product_category = ProductCategory(
                product_name=product_name,
                product_description=product_description,
                primary_category=ai_result['primary_category'],
                sub_category=ai_result['sub_category'],
                seo_tags=ai_result['seo_tags'],
                sustainability_filters=ai_result['sustainability_filters'],
                prompt_used=ai_result['prompt'],
                ai_response=ai_result['response']
            )
            
            db.session.add(product_category)
            db.session.commit()
            
            logger.info(f"Product processed and saved to database with ID: {product_category.id}")
            
            # Return structured response
            return {
                'success': True,
                'id': product_category.id,
                'primary_category': ai_result['primary_category'],
                'sub_category': ai_result['sub_category'],
                'seo_tags': ai_result['seo_tags'],
                'sustainability_filters': ai_result['sustainability_filters'],
                'message': f'Product "{product_name}" categorized successfully'
            }
            
        except BusinessLogicError as e:
            logger.error(f"Business logic error: {str(e)}")
            self._log_prompt(
                module='category_generator',
                prompt=f"Product: {product_name}, Description: {product_description}",
                response='',
                status='error',
                error_message=str(e)
            )
            raise
        except AIServiceError as e:
            logger.error(f"AI service error: {str(e)}")
            self._log_prompt(
                module='category_generator',
                prompt=f"Product: {product_name}, Description: {product_description}",
                response='',
                status='error',
                error_message=str(e)
            )
            raise BusinessLogicError(f"AI service error: {str(e)}")
        except Exception as e:
            logger.error(f"Unexpected error in category generation: {str(e)}")
            self._log_prompt(
                module='category_generator',
                prompt=f"Product: {product_name}, Description: {product_description}",
                response='',
                status='error',
                error_message=str(e)
            )
            raise BusinessLogicError(f"Unexpected error: {str(e)}")
    
    def get_product_history(self, page: int = 1, limit: int = 10) -> Dict[str, Any]:
        """
        Get paginated history of processed products
        
        Args:
            page: Page number (1-indexed)
            limit: Number of results per page
            
        Returns:
            Dictionary with paginated results
        """
        try:
            offset = (page - 1) * limit
            
            query = ProductCategory.query.order_by(ProductCategory.created_at.desc())
            total = query.count()
            
            products = query.offset(offset).limit(limit).all()
            
            return {
                'success': True,
                'total': total,
                'page': page,
                'limit': limit,
                'products': [p.to_dict() for p in products]
            }
        except Exception as e:
            logger.error(f"Error retrieving product history: {str(e)}")
            raise BusinessLogicError(f"Failed to retrieve history: {str(e)}")
    
    def _log_prompt(self, module: str, prompt: str, response: Any, status: str, error_message: str = None):
        """Log prompt and response for debugging"""
        try:
            import json
            prompt_log = PromptLog(
                module=module,
                prompt=prompt,
                response=json.dumps(response) if response else '',
                status=status,
                error_message=error_message
            )
            db.session.add(prompt_log)
            db.session.commit()
        except Exception as e:
            logger.warning(f"Failed to log prompt: {str(e)}")


class ImpactReporter:
    """Business logic for sustainability impact reporting"""
    
    def __init__(self):
        """Initialize with AI service and config"""
        self.config = get_config()
        try:
            self.ai_service = AIService()
        except AIServiceError as e:
            logger.error(f"Failed to initialize AI service: {str(e)}")
            raise BusinessLogicError(f"AI service initialization failed: {str(e)}")
    
    def generate_report(self, order_id: str, product_name: str, quantity: int) -> Dict[str, Any]:
        """
        Generate sustainability impact report for an order
        
        Args:
            order_id: Unique order identifier
            product_name: Name of the product ordered
            quantity: Number of units ordered
            
        Returns:
            Dictionary with impact report details
        """
        try:
            # Validate inputs
            if not order_id or not order_id.strip():
                raise BusinessLogicError("Order ID cannot be empty")
            
            if not product_name or not product_name.strip():
                raise BusinessLogicError("Product name cannot be empty")
            
            if not isinstance(quantity, int) or quantity <= 0:
                raise BusinessLogicError("Quantity must be a positive integer")
            
            order_id = order_id.strip()
            product_name = product_name.strip()
            
            logger.info(f"Generating impact report for order: {order_id}")
            
            # Check if report already exists
            existing_report = SustainabilityReport.query.filter_by(order_id=order_id).first()
            if existing_report:
                logger.warning(f"Report already exists for order: {order_id}")
                raise BusinessLogicError(f"Report already exists for order: {order_id}")
            
            # Calculate environmental impact
            plastic_saved_kg = self._calculate_plastic_saved(quantity)
            carbon_avoided_kg = self._calculate_carbon_avoided(quantity)
            
            # Generate impact statement using AI
            impact_statement = self.ai_service.generate_impact_statement(
                product_name,
                quantity,
                plastic_saved_kg,
                carbon_avoided_kg
            )
            
            # Log the generation
            self._log_prompt(
                module='impact_reporter',
                prompt=f"Order: {order_id}, Product: {product_name}, Quantity: {quantity}",
                response=impact_statement,
                status='success'
            )
            
            # Prepare report data
            report_data = {
                'order_id': order_id,
                'product_name': product_name,
                'quantity': quantity,
                'calculations': {
                    'plastic_saved_kg': plastic_saved_kg,
                    'carbon_avoided_kg': carbon_avoided_kg,
                    'plastic_saved_per_unit_kg': self.config.PLASTIC_SAVED_PER_UNIT_KG,
                    'carbon_avoided_per_unit_kg': self.config.CARBON_AVOIDED_PER_UNIT_KG
                }
            }
            
            # Save to database
            sustainability_report = SustainabilityReport(
                order_id=order_id,
                product_name=product_name,
                quantity=quantity,
                plastic_saved_kg=plastic_saved_kg,
                carbon_avoided_kg=carbon_avoided_kg,
                impact_statement=impact_statement,
                report_data=report_data
            )
            
            db.session.add(sustainability_report)
            db.session.commit()
            
            logger.info(f"Impact report saved to database with ID: {sustainability_report.id}")
            
            # Return structured response
            return {
                'success': True,
                'id': sustainability_report.id,
                'order_id': order_id,
                'product_name': product_name,
                'quantity': quantity,
                'plastic_saved_kg': round(plastic_saved_kg, 2),
                'carbon_avoided_kg': round(carbon_avoided_kg, 2),
                'impact_statement': impact_statement,
                'message': f'Impact report generated successfully for order {order_id}'
            }
            
        except BusinessLogicError as e:
            logger.error(f"Business logic error: {str(e)}")
            self._log_prompt(
                module='impact_reporter',
                prompt=f"Order: {order_id}, Product: {product_name}, Quantity: {quantity}",
                response='',
                status='error',
                error_message=str(e)
            )
            raise
        except AIServiceError as e:
            logger.error(f"AI service error: {str(e)}")
            self._log_prompt(
                module='impact_reporter',
                prompt=f"Order: {order_id}, Product: {product_name}, Quantity: {quantity}",
                response='',
                status='error',
                error_message=str(e)
            )
            raise BusinessLogicError(f"AI service error: {str(e)}")
        except Exception as e:
            logger.error(f"Unexpected error in impact report generation: {str(e)}")
            raise BusinessLogicError(f"Unexpected error: {str(e)}")
    
    def get_report(self, report_id: int) -> Dict[str, Any]:
        """Get a specific report by ID"""
        try:
            report = SustainabilityReport.query.get(report_id)
            if not report:
                raise BusinessLogicError(f"Report with ID {report_id} not found")
            
            return {
                'success': True,
                'report': report.to_dict()
            }
        except Exception as e:
            logger.error(f"Error retrieving report: {str(e)}")
            raise BusinessLogicError(f"Failed to retrieve report: {str(e)}")
    
    def get_report_history(self, page: int = 1, limit: int = 10) -> Dict[str, Any]:
        """Get paginated history of impact reports"""
        try:
            offset = (page - 1) * limit
            
            query = SustainabilityReport.query.order_by(SustainabilityReport.created_at.desc())
            total = query.count()
            
            reports = query.offset(offset).limit(limit).all()
            
            return {
                'success': True,
                'total': total,
                'page': page,
                'limit': limit,
                'reports': [r.to_dict() for r in reports]
            }
        except Exception as e:
            logger.error(f"Error retrieving report history: {str(e)}")
            raise BusinessLogicError(f"Failed to retrieve history: {str(e)}")
    
    def _calculate_plastic_saved(self, quantity: int) -> float:
        """Calculate estimated plastic saved based on quantity"""
        return quantity * self.config.PLASTIC_SAVED_PER_UNIT_KG
    
    def _calculate_carbon_avoided(self, quantity: int) -> float:
        """Calculate estimated carbon emissions avoided based on quantity"""
        return quantity * self.config.CARBON_AVOIDED_PER_UNIT_KG
    
    def _log_prompt(self, module: str, prompt: str, response: str, status: str, error_message: str = None):
        """Log prompt and response for debugging"""
        try:
            prompt_log = PromptLog(
                module=module,
                prompt=prompt,
                response=response,
                status=status,
                error_message=error_message
            )
            db.session.add(prompt_log)
            db.session.commit()
        except Exception as e:
            logger.warning(f"Failed to log prompt: {str(e)}")
