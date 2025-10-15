'''# Arquitetura do Backend - Capeli API

Este documento descreve a arquitetura do backend para o site da Capeli Materiais de Construção. O backend será desenvolvido em Flask e utilizará um banco de dados SQLite para persistência de dados.

## 1. Estrutura de Diretórios

```
/capeli_api
|-- src/
|   |-- models/         # Modelos do banco de dados (SQLAlchemy)
|   |   |-- product.py
|   |   |-- category.py
|   |   |-- news.py
|   |   `-- user.py
|   |-- routes/         # Blueprints do Flask para as rotas da API
|   |   |-- products.py
|   |   |-- categories.py
|   |   |-- news.py
|   |   `-- auth.py
|   |-- static/         # Arquivos estáticos do frontend (build do React)
|   |-- main.py         # Ponto de entrada da aplicação Flask
|   `-- database/
|       `-- app.db      # Arquivo do banco de dados SQLite
|-- venv/             # Ambiente virtual do Python
`-- requirements.txt  # Dependências do projeto
```

## 2. Esquema do Banco de Dados

O banco de dados será composto pelas seguintes tabelas:

### Tabela: `users`

| Coluna      | Tipo          | Descrição                               |
|-------------|---------------|-----------------------------------------|
| `id`        | Integer       | Chave primária auto-incrementada        |
| `email`     | String(120)   | Email único do administrador          |
| `password`  | String(200)   | Hash da senha do administrador          |

### Tabela: `categories`

| Coluna | Tipo        | Descrição                        |
|--------|-------------|----------------------------------|
| `id`   | Integer     | Chave primária auto-incrementada |
| `name` | String(100) | Nome único da categoria          |

### Tabela: `products`

| Coluna        | Tipo          | Descrição                                  |
|---------------|---------------|--------------------------------------------|
| `id`          | Integer       | Chave primária auto-incrementada           |
| `name`        | String(200)   | Nome do produto                            |
| `description` | Text          | Descrição detalhada do produto             |
| `price`       | Float         | Preço do produto                           |
| `image_url`   | String(300)   | URL da imagem do produto                   |
| `featured`    | Boolean       | Indica se o produto está em destaque       |
| `category_id` | Integer       | Chave estrangeira para a tabela `categories` |

### Tabela: `news`

| Coluna    | Tipo        | Descrição                        |
|-----------|-------------|----------------------------------|
| `id`      | Integer     | Chave primária auto-incrementada |
| `title`   | String(200) | Título da novidade               |
| `content` | Text        | Conteúdo da novidade             |
| `date`    | DateTime    | Data de publicação da novidade   |

## 3. Endpoints da API

A API será organizada em blueprints para cada recurso.

### Autenticação (`/api/auth`)

-   `POST /login`: Autentica o administrador e retorna um token JWT.
-   `POST /logout`: Invalida o token JWT do administrador.

### Produtos (`/api/products`)

-   `GET /`: Retorna uma lista de todos os produtos (com filtros por categoria).
-   `GET /<id>`: Retorna os detalhes de um produto específico.
-   `POST /`: Cria um novo produto (requer autenticação).
-   `PUT /<id>`: Atualiza um produto existente (requer autenticação).
-   `DELETE /<id>`: Deleta um produto (requer autenticação).

### Categorias (`/api/categories`)

-   `GET /`: Retorna uma lista de todas as categorias.
-   `POST /`: Cria uma nova categoria (requer autenticação).
-   `PUT /<id>`: Atualiza uma categoria existente (requer autenticação).
-   `DELETE /<id>`: Deleta uma categoria (requer autenticação).

### Novidades (`/api/news`)

-   `GET /`: Retorna uma lista de todas as novidades.
-   `POST /`: Cria uma nova novidade (requer autenticação).
-   `PUT /<id>`: Atualiza uma novidade existente (requer autenticação).
-   `DELETE /<id>`: Deleta uma novidade (requer autenticação).

## 4. Tecnologias

-   **Backend:** Flask, Flask-SQLAlchemy, Flask-Migrate, Flask-JWT-Extended, Flask-CORS
-   **Banco de Dados:** SQLite
-   **Servidor:** Gunicorn

'''
