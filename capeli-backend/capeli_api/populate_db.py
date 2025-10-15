import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from src.main import app
from src.models.user import db
from src.models.product import Product
from src.models.category import Category

# Produtos de exemplo
sample_products = [
    {
        'name': 'Tinta Acrílica Branca 18L',
        'description': 'Tinta acrílica premium para interiores e exteriores. Excelente cobertura e durabilidade.',
        'price': 189.90,
        'image_url': 'https://via.placeholder.com/300x300?text=Tinta+Branca',
        'featured': True,
        'category': 'Tintas'
    },
    {
        'name': 'Tinta Látex Fosca 18L',
        'description': 'Tinta látex fosca ideal para paredes internas. Fácil aplicação e secagem rápida.',
        'price': 149.90,
        'image_url': 'https://via.placeholder.com/300x300?text=Tinta+Látex',
        'featured': True,
        'category': 'Tintas'
    },
    {
        'name': 'Furadeira de Impacto 650W',
        'description': 'Furadeira de impacto profissional com velocidade variável e reversível.',
        'price': 299.90,
        'image_url': 'https://via.placeholder.com/300x300?text=Furadeira',
        'featured': True,
        'category': 'Ferramentas'
    },
    {
        'name': 'Jogo de Chaves 12 Peças',
        'description': 'Conjunto completo de chaves combinadas em aço cromo-vanádio.',
        'price': 89.90,
        'image_url': 'https://via.placeholder.com/300x300?text=Chaves',
        'featured': False,
        'category': 'Ferramentas'
    },
    {
        'name': 'Cano PVC 100mm 6m',
        'description': 'Cano PVC para esgoto, resistente e durável.',
        'price': 45.90,
        'image_url': 'https://via.placeholder.com/300x300?text=Cano+PVC',
        'featured': False,
        'category': 'Hidráulica'
    },
    {
        'name': 'Torneira de Pia Cromada',
        'description': 'Torneira de pia com acabamento cromado, design moderno.',
        'price': 79.90,
        'image_url': 'https://via.placeholder.com/300x300?text=Torneira',
        'featured': False,
        'category': 'Hidráulica'
    },
    {
        'name': 'Fio Elétrico 2,5mm 100m',
        'description': 'Fio elétrico flexível de cobre para instalações residenciais.',
        'price': 129.90,
        'image_url': 'https://via.placeholder.com/300x300?text=Fio+Elétrico',
        'featured': False,
        'category': 'Elétrica'
    },
    {
        'name': 'Disjuntor Bipolar 40A',
        'description': 'Disjuntor termomagnético bipolar de alta qualidade.',
        'price': 35.90,
        'image_url': 'https://via.placeholder.com/300x300?text=Disjuntor',
        'featured': False,
        'category': 'Elétrica'
    },
    {
        'name': 'Cimento CP-II 50kg',
        'description': 'Cimento Portland CP-II para uso geral em construções.',
        'price': 32.90,
        'image_url': 'https://via.placeholder.com/300x300?text=Cimento',
        'featured': False,
        'category': 'Tintas'
    },
    {
        'name': 'Areia Média Ensacada 20kg',
        'description': 'Areia média lavada e peneirada, ideal para argamassa.',
        'price': 8.90,
        'image_url': 'https://via.placeholder.com/300x300?text=Areia',
        'featured': False,
        'category': 'Tintas'
    },
    {
        'name': 'Martelo de Unha 25mm',
        'description': 'Martelo de unha com cabo de madeira, ideal para carpintaria.',
        'price': 24.90,
        'image_url': 'https://via.placeholder.com/300x300?text=Martelo',
        'featured': False,
        'category': 'Ferramentas'
    },
    {
        'name': 'Trena 5m',
        'description': 'Trena metálica com trava automática e fita de aço.',
        'price': 19.90,
        'image_url': 'https://via.placeholder.com/300x300?text=Trena',
        'featured': False,
        'category': 'Ferramentas'
    }
]

with app.app_context():
    # Verifica se já existem produtos
    existing_products = Product.query.count()
    if existing_products > 0:
        print(f'Banco de dados já contém {existing_products} produtos. Pulando população.')
    else:
        print('Populando banco de dados com produtos de exemplo...')
        
        for product_data in sample_products:
            # Busca a categoria
            category = Category.query.filter_by(name=product_data['category']).first()
            if category:
                product = Product(
                    name=product_data['name'],
                    description=product_data['description'],
                    price=product_data['price'],
                    image_url=product_data['image_url'],
                    featured=product_data['featured'],
                    category_id=category.id
                )
                db.session.add(product)
        
        db.session.commit()
        print(f'{len(sample_products)} produtos adicionados com sucesso!')

