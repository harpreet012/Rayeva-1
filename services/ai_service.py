"""
AI Service Layer - Handles all OpenAI API calls
Follows clean architecture principle of separation of concerns
"""

import logging
import json
from typing import Dict, List, Any
from openai import OpenAI, APIError
from config import get_config

# Setup logging
logger = logging.getLogger(__name__)


class AIServiceError(Exception):
    """Custom exception for AI service errors"""
    pass


class AIService:
    """Service class for AI operations using OpenAI API"""
    
    def __init__(self):
        """Initialize AI service with OpenAI client"""
        config = get_config()
        self.api_key = config.OPENAI_API_KEY
        self.model = config.OPENAI_MODEL
        self.categories = config.PRIMARY_CATEGORIES
        self.sustainability_filters = config.SUSTAINABILITY_FILTERS
        
        if not self.api_key:
            raise AIServiceError("OPENAI_API_KEY not configured in environment variables")
        
        self.client = OpenAI(api_key=self.api_key)
    
    def generate_categories_and_tags(self, product_name: str, product_description: str) -> Dict[str, Any]:
        """
        Generate product categories, tags, and sustainability filters using AI
        
        Args:
            product_name: Name of the product
            product_description: Description of the product
            
        Returns:
            Dictionary containing:
                - primary_category: Selected from predefined list
                - sub_category: AI-suggested subcategory
                - seo_tags: List of 5-10 SEO tags
                - sustainability_filters: Relevant sustainability filters
                - prompt: The prompt sent to AI
                - response: Raw response from AI
        """
        try:
            # Create detailed prompt for the AI
            prompt = self._create_category_generation_prompt(
                product_name, 
                product_description
            )
            
            logger.info(f"Sending prompt for product: {product_name}")
            
            # Call OpenAI API
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert e-commerce product categorizer and SEO specialist. Always respond with valid JSON only, no additional text."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.7,
                max_tokens=1000
            )
            
            # Extract response content
            response_text = response.choices[0].message.content.strip()
            logger.info(f"Received response from OpenAI for product: {product_name}")
            
            # Parse JSON response
            try:
                parsed_response = json.loads(response_text)
            except json.JSONDecodeError as e:
                logger.error(f"Failed to parse JSON response: {response_text}")
                raise AIServiceError(f"Invalid JSON response from AI: {str(e)}")
            
            # Validate and structure response
            result = self._validate_and_structure_response(parsed_response, product_name)
            result['prompt'] = prompt
            result['response'] = parsed_response
            
            return result
            
        except APIError as e:
            error_str = str(e)
            logger.error(f"OpenAI API error: {error_str}")
            
            # Use fallback for quota errors to allow testing
            if 'insufficient_quota' in error_str or '429' in error_str:
                logger.warning("Using fallback mock data due to quota limitations")
                return self._generate_fallback_categories(product_name, product_description)
            
            raise AIServiceError(f"OpenAI API error: {error_str}")
        except Exception as e:
            logger.error(f"Unexpected error in category generation: {str(e)}")
            raise AIServiceError(f"Unexpected error: {str(e)}")
    
    def generate_impact_statement(self, product_name: str, quantity: int, 
                                 plastic_saved_kg: float, carbon_avoided_kg: float) -> str:
        """
        Generate a human-readable sustainability impact statement
        
        Args:
            product_name: Name of the product
            quantity: Number of units ordered
            plastic_saved_kg: Estimated plastic saved in kg
            carbon_avoided_kg: Estimated carbon avoided in kg CO2
            
        Returns:
            Human-readable impact statement string
        """
        try:
            prompt = self._create_impact_statement_prompt(
                product_name,
                quantity,
                plastic_saved_kg,
                carbon_avoided_kg
            )
            
            logger.info(f"Generating impact statement for order: {quantity} units of {product_name}")
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert in sustainability communication. Create engaging, inspirational impact statements that highlight environmental benefits. Keep responses concise and impactful."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.8,
                max_tokens=500
            )
            
            impact_statement = response.choices[0].message.content.strip()
            logger.info(f"Generated impact statement successfully")
            
            return impact_statement
            
        except APIError as e:
            error_str = str(e)
            logger.error(f"OpenAI API error during impact statement generation: {error_str}")
            
            # Use fallback for quota errors
            if 'insufficient_quota' in error_str or '429' in error_str:
                logger.warning("Using fallback mock impact statement due to quota limitations")
                return self._generate_fallback_impact_statement(
                    product_name, quantity, plastic_saved_kg, carbon_avoided_kg
                )
            
            raise AIServiceError(f"OpenAI API error: {error_str}")
        except Exception as e:
            logger.error(f"Unexpected error in impact statement generation: {str(e)}")
            raise AIServiceError(f"Unexpected error: {str(e)}")
    
    def _create_category_generation_prompt(self, product_name: str, product_description: str) -> str:
        """Create detailed prompt for category and tag generation"""
        categories_str = ", ".join(self.categories)
        filters_str = ", ".join(self.sustainability_filters)
        
        prompt = f"""
        Analyze the following product and provide structured categorization and sustainability tags.
        
        Product Name: {product_name}
        Product Description: {product_description}
        
        Available Primary Categories: {categories_str}
        
        Available Sustainability Filters: {filters_str}
        
        Respond ONLY with valid JSON in this exact format, no additional text:
        {{
            "primary_category": "One of the provided categories that best fits the product",
            "sub_category": "A specific subcategory within the primary category (e.g., 'Organic Cotton Shirts')",
            "seo_tags": ["tag1", "tag2", "tag3", "tag4", "tag5", "tag6", "tag7", "tag8"],
            "sustainability_filters": ["filter1", "filter2"],
            "reasoning": "Brief explanation of why these were chosen"
        }}
        
        Requirements:
        - Ensure exactly 8 SEO tags (between 5-10)
        - Select only sustainability filters from the provided list
        - SEO tags should be relevant and include the product name variations
        - Tags should be optimized for search engines
        - Sub-category should be specific and descriptive
        """
        
        return prompt.strip()
    
    def _generate_fallback_categories(self, product_name: str, product_description: str) -> Dict[str, Any]:
        """Generate fallback mock data when OpenAI API is unavailable"""
        desc_lower = product_description.lower()
        name_lower = product_name.lower()
        
        # Smart category detection based on keywords
        category_map = {
            'Fashion & Apparel': ['cloth', 'shirt', 'pant', 'dress', 'wear', 'apparel', 'fashion', 'textile'],
            'Home & Living': ['home', 'furniture', 'decor', 'kitchen', 'living', 'household'],
            'Beauty & Personal Care': ['beauty', 'skin', 'hair', 'cosmetic', 'personal', 'care', 'toothbrush', 'soap', 'shampoo'],
            'Food & Beverages': ['food', 'drink', 'beverage', 'edible', 'organic food', 'snack'],
            'Electronics & Tech': ['electronic', 'tech', 'digital', 'device', 'gadget', 'computer'],
            'Sports & Outdoors': ['sport', 'outdoor', 'fitness', 'exercise', 'athletic'],
            'Pet Supplies': ['pet', 'dog', 'cat', 'animal'],
        }
        
        primary_category = 'Home & Living'  # default
        for category, keywords in category_map.items():
            if any(keyword in desc_lower or keyword in name_lower for keyword in keywords):
                primary_category = category
                break
        
        # Smart sustainability filter detection
        sustainability_filters = []
        if any(word in desc_lower for word in ['plastic-free', 'no plastic', 'without plastic']):
            sustainability_filters.append('plastic-free')
        if 'compost' in desc_lower or 'biodegradable' in desc_lower:
            sustainability_filters.append('biodegradable')
        if 'vegan' in desc_lower:
            sustainability_filters.append('vegan')
        if 'recycle' in desc_lower:
            sustainability_filters.append('recycled')
        if 'organic' in desc_lower:
            sustainability_filters.append('organic')
        if 'fair trade' in desc_lower or 'fair-trade' in desc_lower:
            sustainability_filters.append('fair-trade')
        if 'cruelty-free' in desc_lower or 'cruelty free' in desc_lower:
            sustainability_filters.append('cruelty-free')
        
        # Generate SEO tags from product name and description
        words = (name_lower + ' ' + desc_lower).split()
        important_words = [w for w in words if len(w) > 4 and w not in ['designed', 'reduce', 'friendly']]
        seo_tags = list(dict.fromkeys(important_words[:8]))  # Remove duplicates, keep first 8
        
        # Add eco keywords
        eco_tags = ['sustainable', 'eco-friendly', 'green-living', 'zero-waste']
        seo_tags.extend([tag for tag in eco_tags if tag not in seo_tags])
        seo_tags = seo_tags[:10]
        
        return {
            'primary_category': primary_category,
            'sub_category': f'Sustainable {product_name}',
            'seo_tags': seo_tags,
            'sustainability_filters': sustainability_filters if sustainability_filters else ['eco-friendly'],
            'reasoning': '(Mock data - OpenAI quota exceeded. Add billing at platform.openai.com)',
            'prompt': 'Fallback mode - no prompt sent',
            'response': {'note': 'Generated using fallback logic due to API quota limitations'}
        }
    
    def _generate_fallback_impact_statement(self, product_name: str, quantity: int,
                                          plastic_saved_kg: float, carbon_avoided_kg: float) -> str:
        """Generate fallback impact statement when OpenAI API is unavailable"""
        trees_equivalent = round(carbon_avoided_kg / 21, 1)  # Average tree absorbs ~21kg CO2/year
        bottles_equivalent = round(plastic_saved_kg / 0.015)  # Average plastic bottle ~15g
        
        statement = f"By choosing {quantity} units of {product_name}, you've made a significant environmental impact! "
        statement += f"Your order helps save approximately {plastic_saved_kg:.2f}kg of plastic waste "
        statement += f"(equivalent to {bottles_equivalent} plastic bottles) from entering landfills and oceans. "
        statement += f"Additionally, you're avoiding {carbon_avoided_kg:.2f}kg of CO2 emissions "
        statement += f"(equivalent to what {trees_equivalent} trees absorb in a year). "
        statement += "Every sustainable choice counts toward a healthier planet. Thank you for making a difference! "
        statement += "(Note: Mock data generated - OpenAI quota exceeded)"
        
        return statement
    
    def _create_impact_statement_prompt(self, product_name: str, quantity: int,
                                       plastic_saved_kg: float, carbon_avoided_kg: float) -> str:
        """Create prompt for impact statement generation"""
        prompt = f"""
        Create an inspiring and engaging sustainability impact statement for a customer's purchase.
        
        Product: {product_name}
        Quantity Ordered: {quantity} units
        Estimated Plastic Saved: {plastic_saved_kg:.2f} kg
        Estimated Carbon Avoided: {carbon_avoided_kg:.2f} kg CO2
        
        Guidelines:
        - Make it personal and celebratory
        - Include concrete environmental benefits
        - Use comparisons to everyday items for context (e.g., "equivalent to X plastic bottles")
        - Keep it between 2-3 sentences
        - Make it motivational and end on a positive note
        - Avoid technical jargon
        """
        
        return prompt.strip()
    
    def _validate_and_structure_response(self, response: Dict, product_name: str) -> Dict[str, Any]:
        """
        Validate AI response and ensure proper structure
        
        Args:
            response: Dictionary response from AI
            product_name: Name of product
            
        Returns:
            Validated and structured response dictionary
        """
        # Validate required fields
        required_fields = ['primary_category', 'sub_category', 'seo_tags', 'sustainability_filters']
        for field in required_fields:
            if field not in response:
                raise AIServiceError(f"Missing required field in AI response: {field}")
        
        # Validate primary category
        if response['primary_category'] not in self.categories:
            logger.warning(f"AI selected invalid primary category: {response['primary_category']}")
            # Use the first matching category as fallback
            response['primary_category'] = self.categories[0]
        
        # Validate and limit SEO tags (5-10)
        seo_tags = response['seo_tags']
        if not isinstance(seo_tags, list):
            raise AIServiceError("SEO tags must be a list")
        
        seo_tags = seo_tags[:10]  # Limit to 10
        if len(seo_tags) < 5:
            # Pad with product name if insufficient
            while len(seo_tags) < 5:
                seo_tags.append(product_name.lower())
        response['seo_tags'] = seo_tags
        
        # Validate sustainability filters
        filters = response['sustainability_filters']
        if not isinstance(filters, list):
            raise AIServiceError("Sustainability filters must be a list")
        
        # Filter to only valid sustainability filters
        valid_filters = [f for f in filters if f in self.sustainability_filters]
        response['sustainability_filters'] = valid_filters
        
        return response
