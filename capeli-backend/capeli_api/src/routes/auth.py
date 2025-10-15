from flask import Blueprint, request, jsonify
from src.models.user import db, User
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/auth/login', methods=['POST'])
def login():
    """Autentica o administrador e retorna um token JWT"""
    data = request.get_json()
    
    if not data or not data.get('email') or not data.get('password'):
        return jsonify({'error': 'Email e senha são obrigatórios'}), 400
    
    user = User.query.filter_by(email=data['email']).first()
    
    if not user or not user.check_password(data['password']):
        return jsonify({'error': 'Email ou senha inválidos'}), 401
    
    # Cria o token JWT
    access_token = create_access_token(identity=user.id)
    
    return jsonify({
        'access_token': access_token,
        'user': user.to_dict()
    }), 200

@auth_bp.route('/auth/me', methods=['GET'])
@jwt_required()
def get_current_user():
    """Retorna as informações do usuário autenticado"""
    user_id = get_jwt_identity()
    user = User.query.get_or_404(user_id)
    
    return jsonify(user.to_dict()), 200

@auth_bp.route('/auth/change-password', methods=['PUT'])
@jwt_required()
def change_password():
    """Altera a senha do usuário autenticado"""
    user_id = get_jwt_identity()
    user = User.query.get_or_404(user_id)
    
    data = request.get_json()
    
    if not data or not data.get('old_password') or not data.get('new_password'):
        return jsonify({'error': 'Senha antiga e nova senha são obrigatórias'}), 400
    
    # Verifica a senha antiga
    if not user.check_password(data['old_password']):
        return jsonify({'error': 'Senha antiga inválida'}), 401
    
    # Atualiza a senha
    user.set_password(data['new_password'])
    db.session.commit()
    
    return jsonify({'message': 'Senha alterada com sucesso'}), 200

