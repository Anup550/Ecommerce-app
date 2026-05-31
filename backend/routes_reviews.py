from flask import Blueprint, request, jsonify
from models import db, Review, Product, Order, OrderItem
from utils import token_required

reviews_bp = Blueprint('reviews', __name__, url_prefix='/api/reviews')

@reviews_bp.route('/product/<int:product_id>', methods=['GET'])
def get_product_reviews(product_id):
    """Get reviews for a product"""
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    sort_by = request.args.get('sort_by', 'created_at', type=str)
    
    product = Product.query.get(product_id)
    
    if not product:
        return jsonify({'message': 'Product not found'}), 404
    
    query = Review.query.filter_by(product_id=product_id)
    
    if sort_by == 'rating':
        query = query.order_by(Review.rating.desc())
    else:
        query = query.order_by(Review.created_at.desc())
    
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    
    return jsonify({
        'reviews': [review.to_dict() for review in pagination.items],
        'total': pagination.total,
        'pages': pagination.pages,
        'current_page': page
    }), 200


@reviews_bp.route('', methods=['POST'])
@token_required
def create_review(current_user):
    """Create a review for a product"""
    data = request.get_json()
    
    if not data:
        return jsonify({'message': 'No data provided'}), 400
    
    product_id = data.get('product_id')
    rating = data.get('rating')
    title = data.get('title', '')
    comment = data.get('comment', '')
    
    if not product_id or not rating:
        return jsonify({'message': 'Product ID and rating are required'}), 400
    
    if not isinstance(rating, int) or rating < 1 or rating > 5:
        return jsonify({'message': 'Rating must be between 1 and 5'}), 400
    
    product = Product.query.get(product_id)
    
    if not product:
        return jsonify({'message': 'Product not found'}), 404
    
    # Check if user has purchased this product
    order = Order.query.join(OrderItem).filter(
        Order.user_id == current_user.id,
        OrderItem.product_id == product_id
    ).first()
    
    # Check if review already exists
    existing_review = Review.query.filter_by(
        user_id=current_user.id,
        product_id=product_id
    ).first()
    
    if existing_review:
        return jsonify({'message': 'You have already reviewed this product'}), 400
    
    try:
        review = Review(
            user_id=current_user.id,
            product_id=product_id,
            rating=rating,
            title=title,
            comment=comment,
            is_verified_purchase=bool(order)
        )
        
        db.session.add(review)
        
        # Update product rating
        all_reviews = Review.query.filter_by(product_id=product_id).all()
        average_rating = sum(r.rating for r in all_reviews + [review]) / (len(all_reviews) + 1)
        product.rating = round(average_rating, 2)
        
        db.session.commit()
        
        return jsonify({
            'message': 'Review created successfully',
            'review': review.to_dict()
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Error creating review: {str(e)}'}), 500


@reviews_bp.route('/<int:review_id>', methods=['DELETE'])
@token_required
def delete_review(current_user, review_id):
    """Delete a review"""
    review = Review.query.get(review_id)
    
    if not review:
        return jsonify({'message': 'Review not found'}), 404
    
    if review.user_id != current_user.id and not current_user.is_admin:
        return jsonify({'message': 'You can only delete your own reviews'}), 403
    
    try:
        product_id = review.product_id
        db.session.delete(review)
        
        # Update product rating
        all_reviews = Review.query.filter_by(product_id=product_id).all()
        if all_reviews:
            average_rating = sum(r.rating for r in all_reviews) / len(all_reviews)
            product = Product.query.get(product_id)
            product.rating = round(average_rating, 2)
        else:
            product = Product.query.get(product_id)
            product.rating = 0
        
        db.session.commit()
        
        return jsonify({'message': 'Review deleted successfully'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Error deleting review: {str(e)}'}), 500
