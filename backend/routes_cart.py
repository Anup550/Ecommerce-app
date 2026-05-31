from flask import Blueprint, request, jsonify
from models import db, CartItem, Product
from utils import token_required

cart_bp = Blueprint('cart', __name__, url_prefix='/api/cart')

@cart_bp.route('', methods=['GET'])
@token_required
def get_cart(current_user):
    """Get user's shopping cart"""
    cart_items = CartItem.query.filter_by(user_id=current_user.id).all()
    
    total_price = sum(item.product.price * item.quantity for item in cart_items)
    item_count = sum(item.quantity for item in cart_items)
    
    return jsonify({
        'items': [item.to_dict() for item in cart_items],
        'total_price': total_price,
        'item_count': item_count
    }), 200


@cart_bp.route('/add', methods=['POST'])
@token_required
def add_to_cart(current_user):
    """Add product to cart"""
    data = request.get_json()
    
    if not data:
        return jsonify({'message': 'No data provided'}), 400
    
    product_id = data.get('product_id')
    quantity = data.get('quantity', 1)
    
    if not product_id:
        return jsonify({'message': 'Product ID is required'}), 400
    
    if quantity < 1:
        return jsonify({'message': 'Quantity must be at least 1'}), 400
    
    product = Product.query.get(product_id)
    
    if not product or not product.is_active:
        return jsonify({'message': 'Product not found'}), 404
    
    if product.stock < quantity:
        return jsonify({'message': f'Insufficient stock. Available: {product.stock}'}), 400
    
    # Check if product already in cart
    cart_item = CartItem.query.filter_by(user_id=current_user.id, product_id=product_id).first()
    
    try:
        if cart_item:
            cart_item.quantity += quantity
        else:
            cart_item = CartItem(
                user_id=current_user.id,
                product_id=product_id,
                quantity=quantity
            )
            db.session.add(cart_item)
        
        db.session.commit()
        
        return jsonify({
            'message': 'Product added to cart',
            'item': cart_item.to_dict()
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Error adding to cart: {str(e)}'}), 500


@cart_bp.route('/<int:cart_item_id>', methods=['PUT'])
@token_required
def update_cart_item(current_user, cart_item_id):
    """Update cart item quantity"""
    cart_item = CartItem.query.filter_by(id=cart_item_id, user_id=current_user.id).first()
    
    if not cart_item:
        return jsonify({'message': 'Cart item not found'}), 404
    
    data = request.get_json()
    
    if not data:
        return jsonify({'message': 'No data provided'}), 400
    
    quantity = data.get('quantity')
    
    if quantity is None:
        return jsonify({'message': 'Quantity is required'}), 400
    
    if quantity < 1:
        return jsonify({'message': 'Quantity must be at least 1'}), 400
    
    if cart_item.product.stock < quantity:
        return jsonify({'message': f'Insufficient stock. Available: {cart_item.product.stock}'}), 400
    
    try:
        cart_item.quantity = quantity
        db.session.commit()
        
        return jsonify({
            'message': 'Cart item updated',
            'item': cart_item.to_dict()
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Error updating cart: {str(e)}'}), 500


@cart_bp.route('/<int:cart_item_id>', methods=['DELETE'])
@token_required
def remove_from_cart(current_user, cart_item_id):
    """Remove item from cart"""
    cart_item = CartItem.query.filter_by(id=cart_item_id, user_id=current_user.id).first()
    
    if not cart_item:
        return jsonify({'message': 'Cart item not found'}), 404
    
    try:
        db.session.delete(cart_item)
        db.session.commit()
        
        return jsonify({'message': 'Item removed from cart'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Error removing item: {str(e)}'}), 500


@cart_bp.route('/clear', methods=['POST'])
@token_required
def clear_cart(current_user):
    """Clear entire cart"""
    try:
        CartItem.query.filter_by(user_id=current_user.id).delete()
        db.session.commit()
        
        return jsonify({'message': 'Cart cleared'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Error clearing cart: {str(e)}'}), 500
