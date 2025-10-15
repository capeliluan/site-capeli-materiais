from flask import Blueprint, request, jsonify
from src.models.user import db
from src.models.product import Product
from src.models.category import Category
from flask_jwt_extended import jwt_required

products_bp = Blueprint('products', __name__)

@products_bp.route('/products', methods=['GET'])
def get_products():
    """Retorna todos os produtos, com filtro opcional por categoria"""
    category_id = request.args.get('category_id', type=int)
    
    if category_id:
        products = Product.query.filter_by(category_id=category_id).all()
    else:
        products = Product.query.all()
    
    return jsonify([product.to_dict() for product in products]), 200

@products_bp.route('/products/<int:product_id>', methods=['GET'])
def get_product(product_id):
    """Retorna um produto específico"""
    product = Product.query.get_or_404(product_id)
    return jsonify(product.to_dict()), 200

@products_bp.route('/products', methods=['POST'])
@jwt_required()
def create_product():
    """Cria um novo produto (requer autenticação)"""
    data = request.get_json()
    
    if not data or not data.get('name') or not data.get('price') or not data.get('category_id'):
        return jsonify({'error': 'Nome, preço e categoria são obrigatórios'}), 400
    
    # Verifica se a categoria existe
    category = Category.query.get(data['category_id'])
    if not category:
        return jsonify({'error': 'Categoria não encontrada'}), 404
    
    product = Product(
        name=data['name'],
        description=data.get('description', ''),
        price=data['price'],
        image_url=data.get('image_url', ''),
        featured=data.get('featured', False),
        category_id=data['category_id']
    )
    
    db.session.add(product)
    db.session.commit()
    
    return jsonify(product.to_dict()), 201

@products_bp.route('/products/<int:product_id>', methods=['PUT'])
@jwt_required()
def update_product(product_id):
    """Atualiza um produto existente (requer autenticação)"""
    product = Product.query.get_or_404(product_id)
    data = request.get_json()
    
    if not data:
        return jsonify({'error': 'Dados inválidos'}), 400
    
    # Atualiza os campos se fornecidos
    if 'name' in data:
        product.name = data['name']
    if 'description' in data:
        product.description = data['description']
    if 'price' in data:
        product.price = data['price']
    if 'image_url' in data:
        product.image_url = data['image_url']
    if 'featured' in data:
        product.featured = data['featured']
    if 'category_id' in data:
        # Verifica se a categoria existe
        category = Category.query.get(data['category_id'])
        if not category:
            return jsonify({'error': 'Categoria não encontrada'}), 404
        product.category_id = data['category_id']
    
    db.session.commit()
    
    return jsonify(product.to_dict()), 200

@products_bp.route('/products/<int:product_id>', methods=['DELETE'])
@jwt_required()
def delete_product(product_id):
    """Deleta um produto (requer autenticação)"""
    product = Product.query.get_or_404(product_id)
    
    db.session.delete(product)
    db.session.commit()
    
    return jsonify({'message': 'Produto deletado com sucesso'}), 200

