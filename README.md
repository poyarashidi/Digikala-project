# DijiKala - Django E-commerce Platform

DijiKala is a Django-based e-commerce web application inspired by Digikala, one of Iran's largest online shopping platforms.

The project is developed to practice backend web development using Python, Django, and PostgreSQL.

## Features

- User registration, login, and logout
- Customer account management
- Customer-to-seller conversion
- Role-based access using Django Groups
- Seller dashboard
- Store creation and management
- Multiple stores per seller
- Product management
- Shopping cart
- Order management

## Technologies

- Python 3.12
- Django 6.1
- PostgreSQL
- HTML
- CSS
- Git & GitHub

## Project Structure

```text
DijiKala/
│
├── accounts/
├── cart/
├── config/
│   └── settings/
│       ├── base.py
│       ├── dev.py
│       └── prod.py
│
├── orders/
├── payments/
├── stores/
├── static/
├── templates/
│
├── .gitignore
├── manage.py
└── requirements.txt
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/poyarashidi/Digikala-project.git
cd Digikala-project
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root directory.

Add your own configuration:

```env
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

DB_NAME=your-database-name
DB_USER=your-database-user
DB_PASSWORD=your-database-password
DB_HOST=localhost
DB_PORT=5432
```

**Important:** Never upload your `.env` file or expose your secret keys and database credentials.

### 5. Create the PostgreSQL database

Create a PostgreSQL database and configure its credentials in your `.env` file.

### 6. Apply database migrations

```bash
python manage.py migrate
```

### 7. Create a superuser

```bash
python manage.py createsuperuser
```

### 8. Run the development server

```bash
python manage.py runserver
```

Open your browser and visit:

http://127.0.0.1:8000/

## Development

This project is continuously developed as a backend engineering learning project.

## Author

**Pouya Rashidi**

GitHub: [@poyarashidi](https://github.com/poyarashidi)

Repository: [DijiKala](https://github.com/poyarashidi/Digikala-project)
