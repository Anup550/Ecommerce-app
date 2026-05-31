from flask import Blueprint, request, jsonify
from models import db, User
from utils import token_required
import re

users_bp = Blueprint('users', __name__, url_prefix='/api/users')

@users_bp.route('/profile', methods=['GET'])
@token_required
def get_profile(current_user):
    """Get user profile"""
    return jsonify(current_user.to_dict()), 200


@users_bp.route('/profile', methods=['PUT'])
@token_required
def update_profile(current_user):
    """Update user profile"""
    data = request.get_json()
    
    if not data:
        return jsonify({'message': 'No data provided'}), 400
    
    try:
        if 'full_name' in data:
            current_user.full_name = data['full_name'].strip()
        
        if 'phone' in data:
            current_user.phone = data['phone'].strip()
        
        if 'address' in data:
            current_user.address = data['address'].strip()
        
        if 'city' in data:
            current_user.city = data['city'].strip()
        
        if 'country' in data:
            current_user.country = data['country'].strip()
        
        if 'postal_code' in data:
            current_user.postal_code = data['postal_code'].strip()
        
        if 'email' in data:
            email = data['email'].strip()
            pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
            if not re.match(pattern, email):
                return jsonify({'message': 'Invalid email format'}), 400
            
            existing = User.query.filter_by(email=email).first()
            if existing and existing.id != current_user.id:
                return jsonify({'message': 'Email already in use'}), 409
            
            current_user.email = email
        
        db.session.commit()
        
        return jsonify({
            'message': 'Profile updated successfully',
            'user': current_user.to_dict()
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Error updating profile: {str(e)}'}), 500


@users_bp.route('/password', methods=['PUT'])
@token_required
def change_password(current_user):
    """Change user password"""
    data = request.get_json()
    
    if not data:
        return jsonify({'message': 'No data provided'}), 400
    
    old_password = data.get('old_password', '')
    new_password = data.get('new_password', '')
    
    if not old_password or not new_password:
        return jsonify({'message': 'Old and new passwords are required'}), 400
    
    if not current_user.check_password(old_password):
        return jsonify({'message': 'Incorrect old password'}), 401
    
    if len(new_password) < 6:
        return jsonify({'message': 'New password must be at least 6 characters'}), 400
    
    if old_password == new_password:
        return jsonify({'message': 'New password must be different from old password'}), 400
    
    try:
        current_user.set_password(new_password)
        db.session.commit()
        
        return jsonify({'message': 'Password changed successfully'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Error changing password: {str(e)}'}), 500
