from flask import Blueprint, request, jsonify
from models import db, Product
from utils import token_required
from sqlalchemy import and_, or_

products_bp = Blueprint('products', __name__, url_prefix='/api/products')

@products_bp.route('', methods=['GET'])
def get_products():
    """Get all products with filters"""
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 12, type=int)
    category = request.args.get('category', '', type=str)
    search = request.args.get('search', '', type=str)
    sort_by = request.args.get('sort_by', 'created_at', type=str)
    order = request.args.get('order', 'desc', type=str)
    
    query = Product.query.filter_by(is_active=True)
    
    if category:
        query = query.filter_by(category=category)
    
    if search:
        query = query.filter(or_(
            Product.name.ilike(f'%{search}%'),
            Product.description.ilike(f'%{search}%')
        ))
    
    # Sorting
    if sort_by == 'price':
        if order == 'asc':
            query = query.order_by(Product.price.asc())
        else:
            query = query.order_by(Product.price.desc())
    elif sort_by == 'rating':
        if order == 'asc':
            query = query.order_by(Product.rating.asc())
        else:
            query = query.order_by(Product.rating.desc())
    else:
        if order == 'asc':
            query = query.order_by(Product.created_at.asc())
        else:
            query = query.order_by(Product.created_at.desc())
    
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    
    return jsonify({
        'products': [product.to_dict() for product in pagination.items],
        'total': pagination.total,
        'pages': pagination.pages,
        'current_page': page,
        'per_page': per_page
    }), 200


@products_bp.route('/<int:product_id>', methods=['GET'])
def get_product(product_id):
    """Get single product details"""
    product = Product.query.get(product_id)
    
    if not product or not product.is_active:
        return jsonify({'message': 'Product not found'}), 404
    
    product_data = product.to_dict()
    product_data['reviews'] = [review.to_dict() for review in product.reviews]
    product_data['average_rating'] = product.rating
    product_data['review_count'] = len(product.reviews)
    
    return jsonify(product_data), 200


@products_bp.route('/categories', methods=['GET'])
def get_categories():
    """Get all product categories"""
    categories = db.session.query(Product.category).distinct().filter(Product.is_active == True).all()
    categories = [cat[0] for cat in categories if cat[0]]
    return jsonify({'categories': sorted(categories)}), 200


# Admin routes
@products_bp.route('', methods=['POST'])
@token_required
def create_product(current_user):
    """Create new product (admin only)"""
    if not current_user.is_admin:
        return jsonify({'message': 'Admin access required'}), 403
    
    data = request.get_json()
    
    if not data:
        return jsonify({'message': 'No data provided'}), 400
    
    name = data.get('name', '').strip()
    price = data.get('price')
    category = data.get('category', '').strip()
    
    if not name or not price or not category:
        return jsonify({'message': 'Name, price, and category are required'}), 400
    
    try:
        product = Product(
            name=name,
            description=data.get('description', ''),
            price=float(price),
            original_price=data.get('original_price'),
            category=category,
            stock=data.get('stock', 0),
            image_url=data.get('image_url', '')
        )
        
        db.session.add(product)
        db.session.commit()
        
        return jsonify({
            'message': 'Product created successfully',
            'product': product.to_dict()
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Error creating product: {str(e)}'}), 500


@products_bp.route('/<int:product_id>', methods=['PUT'])
@token_required
def update_product(current_user, product_id):
    """Update product (admin only)"""
    if not current_user.is_admin:
        return jsonify({'message': 'Admin access required'}), 403
    
    product = Product.query.get(product_id)
    
    if not product:
        return jsonify({'message': 'Product not found'}), 404
    
    data = request.get_json()
    
    if not data:
        return jsonify({'message': 'No data provided'}), 400
    
    try:
        if 'name' in data:
            product.name = data['name'].strip()
        if 'description' in data:
            product.description = data['description']
        if 'price' in data:
            product.price = float(data['price'])
        if 'original_price' in data:
            product.original_price = data['original_price']
        if 'category' in data:
            product.category = data['category'].strip()
        if 'stock' in data:
            product.stock = int(data['stock'])
        if 'image_url' in data:
            product.image_url = data['image_url']
        if 'is_active' in data:
            product.is_active = data['is_active']
        
        db.session.commit()
        
        return jsonify({
            'message': 'Product updated successfully',
            'product': product.to_dict()
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Error updating product: {str(e)}'}), 500


@products_bp.route('/<int:product_id>', methods=['DELETE'])
@token_required
def delete_product(current_user, product_id):
    """Delete product (admin only)"""
    if not current_user.is_admin:
        return jsonify({'message': 'Admin access required'}), 403
    
    product = Product.query.get(product_id)
    
    if not product:
        return jsonify({'message': 'Product not found'}), 404
    
    try:
        db.session.delete(product)
        db.session.commit()
        return jsonify({'message': 'Product deleted successfully'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Error deleting product: {str(e)}'}), 500
