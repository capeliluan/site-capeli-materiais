from flask import Blueprint, request, jsonify
from src.models.user import db
from src.models.category import Category
from flask_jwt_extended import jwt_required

categories_bp = Blueprint('categories', __name__)

@categories_bp.route('/categories', methods=['GET'])
def get_categories():
    """Retorna todas as categorias"""
    categories = Category.query.all()
    return jsonify([category.to_dict() for category in categories]), 200

@categories_bp.route('/categories/<int:category_id>', methods=['GET'])
def get_category(category_id):
    """Retorna uma categoria específica"""
    category = Category.query.get_or_404(category_id)
    return jsonify(category.to_dict()), 200

@categories_bp.route('/categories', methods=['POST'])
@jwt_required()
def create_category():
    """Cria uma nova categoria (requer autenticação)"""
    data = request.get_json()
    
    if not data or not data.get('name'):
        return jsonify({'error': 'Nome é obrigatório'}), 400
    
    # Verifica se a categoria já existe
    existing_category = Category.query.filter_by(name=data['name']).first()
    if existing_category:
        return jsonify({'error': 'Categoria já existe'}), 400
    
    category = Category(name=data['name'])
    
    db.session.add(category)
    db.session.commit()
    
    return jsonify(category.to_dict()), 201

@categories_bp.route('/categories/<int:category_id>', methods=['PUT'])
@jwt_required()
def update_category(category_id):
    """Atualiza uma categoria existente (requer autenticação)"""
    category = Category.query.get_or_404(category_id)
    data = request.get_json()
    
    if not data or not data.get('name'):
        return jsonify({'error': 'Nome é obrigatório'}), 400
    
    # Verifica se o novo nome já existe em outra categoria
    existing_category = Category.query.filter_by(name=data['name']).first()
    if existing_category and existing_category.id != category_id:
        return jsonify({'error': 'Categoria já existe'}), 400
    
    category.name = data['name']
    db.session.commit()
    
    return jsonify(category.to_dict()), 200

@categories_bp.route('/categories/<int:category_id>', methods=['DELETE'])
@jwt_required()
def delete_category(category_id):
    """Deleta uma categoria (requer autenticação)"""
    category = Category.query.get_or_404(category_id)
    
    # Verifica se há produtos associados
    if category.products:
        return jsonify({'error': 'Não é possível deletar categoria com produtos associados'}), 400
    
    db.session.delete(category)
    db.session.commit()
    
    return jsonify({'message': 'Categoria deletada com sucesso'}), 200

