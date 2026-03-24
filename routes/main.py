"""Flask routes for API and server-rendered web pages."""

from functools import wraps

from flask import Blueprint, request, jsonify, render_template, session, redirect, url_for
from services.business_logic import CategoryGenerator, ImpactReporter, BusinessLogicError
import logging

logger = logging.getLogger(__name__)

# Create blueprints
api_bp = Blueprint('api', __name__)
web_bp = Blueprint('web', __name__)


def login_required(f):
    @wraps(f)
    def wrap(*args, **kwargs):
        if "user" not in session:
            return redirect(url_for("web.login"))
        return f(*args, **kwargs)
    return wrap


def api_login_required(f):
    @wraps(f)
    def wrap(*args, **kwargs):
        if "user" not in session:
            return jsonify({"success": False, "error": "Authentication required"}), 401
        return f(*args, **kwargs)
    return wrap


def process_impact(form_data):
    """Normalize form fields and call impact business logic service."""
    order_id = (form_data.get("order_id") or form_data.get("orderId") or "").strip()
    product_name = (form_data.get("product_name") or form_data.get("impactProductName") or "").strip()
    quantity_raw = form_data.get("quantity", "0")

    try:
        quantity = int(quantity_raw)
    except (TypeError, ValueError):
        raise BusinessLogicError("quantity must be a positive integer")

    reporter = ImpactReporter()
    return reporter.generate_report(order_id, product_name, quantity)


# ============================================================================
# API Routes for Category Generator Module
# ============================================================================

@api_bp.route('/categories/generate', methods=['POST'])
@api_login_required
def generate_categories():
    """
    Generate categories and tags for a product
    
    Request JSON:
    {
        "product_name": "Bamboo Toothbrush",
        "product_description": "Eco-friendly toothbrush made from sustainable bamboo..."
    }
    
    Response JSON:
    {
        "success": true,
        "id": 1,
        "primary_category": "Home & Living",
        "sub_category": "Oral Care",
        "seo_tags": ["bamboo", "toothbrush", "eco-friendly", ...],
        "sustainability_filters": ["plastic-free", "biodegradable"]
    }
    """
    try:
        # Validate request
        if not request.is_json:
            return jsonify({'success': False, 'error': 'Request must be JSON'}), 400
        
        data = request.get_json()
        
        # Extract and validate fields
        product_name = data.get('product_name', '').strip()
        product_description = data.get('product_description', '').strip()
        
        if not product_name:
            return jsonify({'success': False, 'error': 'product_name is required'}), 400
        
        if not product_description:
            return jsonify({'success': False, 'error': 'product_description is required'}), 400
        
        # Process with business logic
        generator = CategoryGenerator()
        result = generator.process_product(product_name, product_description)
        
        return jsonify(result), 201
        
    except BusinessLogicError as e:
        logger.error(f"Business logic error: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 422
    except Exception as e:
        logger.error(f"Unexpected error in category generation: {str(e)}")
        return jsonify({'success': False, 'error': 'Internal server error'}), 500


@api_bp.route('/categories/history', methods=['GET'])
@api_login_required
def get_category_history():
    """
    Get paginated history of processed products
    
    Query Parameters:
    - page: Page number (default: 1)
    - limit: Results per page (default: 10)
    
    Response JSON:
    {
        "success": true,
        "total": 50,
        "page": 1,
        "limit": 10,
        "products": [...]
    }
    """
    try:
        page = request.args.get('page', 1, type=int)
        limit = request.args.get('limit', 10, type=int)
        
        # Validate pagination parameters
        if page < 1:
            page = 1
        if limit < 1 or limit > 100:
            limit = 10
        
        generator = CategoryGenerator()
        result = generator.get_product_history(page=page, limit=limit)
        
        return jsonify(result), 200
        
    except BusinessLogicError as e:
        logger.error(f"Business logic error: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 422
    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        return jsonify({'success': False, 'error': 'Internal server error'}), 500


# ============================================================================
# API Routes for Impact Reporter Module
# ============================================================================

@api_bp.route('/impact/generate', methods=['POST'])
@api_login_required
def generate_impact_report():
    """
    Generate sustainability impact report for an order
    
    Request JSON:
    {
        "order_id": "ORD-12345",
        "product_name": "Reusable Water Bottle",
        "quantity": 5
    }
    
    Response JSON:
    {
        "success": true,
        "id": 1,
        "order_id": "ORD-12345",
        "product_name": "Reusable Water Bottle",
        "quantity": 5,
        "plastic_saved_kg": 0.75,
        "carbon_avoided_kg": 4.25,
        "impact_statement": "..."
    }
    """
    try:
        # Validate request
        if not request.is_json:
            return jsonify({'success': False, 'error': 'Request must be JSON'}), 400
        
        data = request.get_json()
        
        # Extract and validate fields
        order_id = data.get('order_id', '').strip()
        product_name = data.get('product_name', '').strip()
        quantity = data.get('quantity')
        
        if not order_id:
            return jsonify({'success': False, 'error': 'order_id is required'}), 400
        
        if not product_name:
            return jsonify({'success': False, 'error': 'product_name is required'}), 400
        
        if not isinstance(quantity, int) or quantity <= 0:
            return jsonify({'success': False, 'error': 'quantity must be a positive integer'}), 400
        
        # Process with business logic
        reporter = ImpactReporter()
        result = reporter.generate_report(order_id, product_name, quantity)
        
        return jsonify(result), 201
        
    except BusinessLogicError as e:
        logger.error(f"Business logic error: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 422
    except Exception as e:
        logger.error(f"Unexpected error in impact generation: {str(e)}")
        return jsonify({'success': False, 'error': 'Internal server error'}), 500


@api_bp.route('/impact/report/<int:report_id>', methods=['GET'])
@api_login_required
def get_impact_report(report_id):
    """
    Get a specific impact report by ID
    
    Response JSON:
    {
        "success": true,
        "report": {...}
    }
    """
    try:
        reporter = ImpactReporter()
        result = reporter.get_report(report_id)
        
        return jsonify(result), 200
        
    except BusinessLogicError as e:
        logger.error(f"Business logic error: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 404
    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        return jsonify({'success': False, 'error': 'Internal server error'}), 500


@api_bp.route('/impact/history', methods=['GET'])
@api_login_required
def get_impact_history():
    """
    Get paginated history of impact reports
    
    Query Parameters:
    - page: Page number (default: 1)
    - limit: Results per page (default: 10)
    
    Response JSON:
    {
        "success": true,
        "total": 50,
        "page": 1,
        "limit": 10,
        "reports": [...]
    }
    """
    try:
        page = request.args.get('page', 1, type=int)
        limit = request.args.get('limit', 10, type=int)
        
        # Validate pagination parameters
        if page < 1:
            page = 1
        if limit < 1 or limit > 100:
            limit = 10
        
        reporter = ImpactReporter()
        result = reporter.get_report_history(page=page, limit=limit)
        
        return jsonify(result), 200
        
    except BusinessLogicError as e:
        logger.error(f"Business logic error: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 422
    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        return jsonify({'success': False, 'error': 'Internal server error'}), 500


@api_bp.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'success': True, 'status': 'healthy'}), 200


# ============================================================================
# Web Routes for Frontend
# ============================================================================

@web_bp.route('/', methods=['GET'])
def index():
    return redirect(url_for('web.dashboard'))


@web_bp.route('/login', methods=['GET', 'POST'])
def login():
    """Simple session-based login for demo authentication."""
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        if not username:
            return render_template('login.html', error='Username is required')

        session['user'] = username
        return redirect(url_for('web.dashboard'))

    return render_template('login.html')


@web_bp.route('/logout', methods=['GET'])
def logout():
    session.clear()
    return redirect(url_for('web.login'))


@web_bp.route('/dashboard', methods=['GET'])
@login_required
def dashboard():
    return render_template('dashboard.html', user=session.get('user'))


@web_bp.route('/categories', methods=['GET'])
@login_required
def categories_page():
    """Categories module page"""
    return render_template('categories.html')


@web_bp.route('/impact', methods=['GET'])
@login_required
def impact_page():
    """Impact reporting module page"""
    return render_template('impact.html')


@web_bp.route('/generate-report', methods=['POST'])
@login_required
def generate_report():
    """Process impact form submission and render server-side result page."""
    try:
        result = process_impact(request.form)
        return render_template('result.html', result=result)
    except BusinessLogicError as e:
        logger.error(f"Impact generation validation error: {str(e)}")
        return render_template('impact.html', error=str(e)), 422
    except Exception as e:
        logger.error(f"Unexpected impact generation error: {str(e)}")
        return render_template('impact.html', error='Internal server error'), 500
