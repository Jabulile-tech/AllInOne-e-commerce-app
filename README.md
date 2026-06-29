# AllIn One eCommerce

A full-stack Django eCommerce platform where vendors can list products and buyers can browse, cart, checkout, and leave reviews.

## Features

- **Vendor portal** — create and manage stores, add/edit/delete products with category tagging
- **Buyer flow** — browse by category or keyword, add to cart, checkout with stock validation, invoice emailed on purchase
- **Reviews** — verified purchase badge; only buyers can leave reviews
- **Password reset** — email-based token flow
- **REST API** — token-authenticated endpoints for stores, products, and reviews (Django REST Framework)
- **Reddit feed** — live r/django posts fetched via the Reddit RSS API using the `requests` module

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Django 4.2 · Python 3.13 |
| Database | MySQL 8 (PyMySQL connector) |
| API | Django REST Framework 3.15 |
| Frontend | Django templates · Font Awesome 6 |
| Config | python-decouple |

## REST API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/auth/token/` | Obtain auth token |
| GET | `/api/stores/` | List all stores |
| GET/PUT/DELETE | `/api/stores/<id>/` | Store detail (owner only for write) |
| GET/POST | `/api/stores/<id>/products/` | List / create products |
| GET/PUT/DELETE | `/api/stores/<id>/products/<id>/` | Product detail |
| GET | `/api/stores/<id>/products/<id>/reviews/` | Product reviews |

## Setup

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Copy and fill in environment variables
cp .env.example .env

# 3. Create the MySQL database
mysql -u root -p -e "CREATE DATABASE ecommerce_db;"

# 4. Apply migrations
python manage.py migrate

# 5. Run the development server
python manage.py runserver
```

## Environment Variables

See `.env.example` for all required variables. Key ones:

```
SECRET_KEY=...
DB_NAME=ecommerce_db
DB_USER=...
DB_PASSWORD=...
DB_HOST=localhost
DB_PORT=3306
```

## Screenshots

![AllIn One eCommerce](Planning/diagrams/ecommerceClassDiagram.drawio%20(1).pdf)
