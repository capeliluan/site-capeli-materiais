from flask import Blueprint, request, jsonify
from src.models.user import db
from src.models.news import News
from flask_jwt_extended import jwt_required
from datetime import datetime

news_bp = Blueprint('news', __name__)

@news_bp.route('/news', methods=['GET'])
def get_news():
    """Retorna todas as novidades, ordenadas por data (mais recentes primeiro)"""
    news_list = News.query.order_by(News.date.desc()).all()
    return jsonify([news.to_dict() for news in news_list]), 200

@news_bp.route('/news/<int:news_id>', methods=['GET'])
def get_news_item(news_id):
    """Retorna uma novidade específica"""
    news = News.query.get_or_404(news_id)
    return jsonify(news.to_dict()), 200

@news_bp.route('/news', methods=['POST'])
@jwt_required()
def create_news():
    """Cria uma nova novidade (requer autenticação)"""
    data = request.get_json()
    
    if not data or not data.get('title') or not data.get('content'):
        return jsonify({'error': 'Título e conteúdo são obrigatórios'}), 400
    
    news = News(
        title=data['title'],
        content=data['content'],
        date=datetime.utcnow()
    )
    
    db.session.add(news)
    db.session.commit()
    
    return jsonify(news.to_dict()), 201

@news_bp.route('/news/<int:news_id>', methods=['PUT'])
@jwt_required()
def update_news(news_id):
    """Atualiza uma novidade existente (requer autenticação)"""
    news = News.query.get_or_404(news_id)
    data = request.get_json()
    
    if not data:
        return jsonify({'error': 'Dados inválidos'}), 400
    
    # Atualiza os campos se fornecidos
    if 'title' in data:
        news.title = data['title']
    if 'content' in data:
        news.content = data['content']
    
    db.session.commit()
    
    return jsonify(news.to_dict()), 200

@news_bp.route('/news/<int:news_id>', methods=['DELETE'])
@jwt_required()
def delete_news(news_id):
    """Deleta uma novidade (requer autenticação)"""
    news = News.query.get_or_404(news_id)
    
    db.session.delete(news)
    db.session.commit()
    
    return jsonify({'message': 'Novidade deletada com sucesso'}), 200

