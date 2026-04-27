# ShopHub - E-Commerce Web Application

A full-stack, production-ready e-commerce application built with **FastAPI** (Python) and **React** (TypeScript).

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Features

### Customer-Facing
- **Product Browsing** - Browse products by category with search, filtering, sorting, and pagination
- **Product Details** - Detailed product pages with images, pricing, and stock information
- **Shopping Cart** - Add/remove/update items with real-time totals
- **Checkout** - Complete order placement with shipping information
- **Order Management** - View order history, track status, cancel pending orders
- **User Authentication** - Secure signup, login, and logout with JWT tokens

### Admin Panel
- **Dashboard** - Overview of users, products, orders, and revenue
- **Product Management** - Create, edit, and deactivate products
- **Order Management** - View all orders and update order status
- **User Management** - View all users and toggle active/inactive status

### Technical Highlights
- Fully responsive design (mobile, tablet, desktop)
- Async backend with SQLAlchemy 2.0 and async sessions
- JWT-based authentication with password hashing (bcrypt)
- Input validation with Pydantic v2
- CORS configured for frontend-backend communication
- Database seeded with sample data for demo purposes
- Comprehensive API with OpenAPI/Swagger documentation

## Tech Stack

| Layer     | Technology                                |
|-----------|-------------------------------------------|
| Frontend  | React 19, TypeScript, Tailwind CSS v4, Vite |
| Backend   | FastAPI, SQLAlchemy 2.0, Pydantic v2      |
| Database  | SQLite (easily swappable to PostgreSQL)   |
| Auth      | JWT (python-jose) + bcrypt (passlib)      |
| Testing   | Pytest + pytest-asyncio (backend)         |

## Quick Start

### Prerequisites
- **Python 3.11+**
- **Node.js 18+**
- **npm** or **yarn**

### 1. Clone the repository

```bash
git clone <repository-url>
cd ecommerce-app
```

### 2. Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -e ".[dev]"

# Start the server
uvicorn app.main:app --reload --port 8000
```

The API will be available at `http://localhost:8000`.
API documentation: `http://localhost:8000/docs`

### 3. Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

The app will be available at `http://localhost:5173`.

### Demo Accounts

| Role  | Email             | Password     |
|-------|-------------------|--------------|
| Admin | admin@shophub.com | admin123456  |
| User  | user@shophub.com  | user123456   |

## Project Structure

```
ecommerce-app/
├── backend/
│   ├── app/
│   │   ├── models/          # SQLAlchemy models
│   │   ├── schemas/         # Pydantic schemas
│   │   ├── routers/         # API route handlers
│   │   ├── services/        # Business logic (auth)
│   │   ├── utils/           # Helpers (security)
│   │   ├── config.py        # App configuration
│   │   ├── database.py      # Database setup
│   │   ├── main.py          # FastAPI app entry
│   │   └── seed.py          # Demo data seeder
│   ├── tests/               # Backend tests
│   └── pyproject.toml       # Python dependencies
├── frontend/
│   ├── src/
│   │   ├── components/      # Reusable UI components
│   │   ├── context/         # React contexts (Auth, Cart)
│   │   ├── pages/           # Page components
│   │   ├── services/        # API client
│   │   ├── types/           # TypeScript interfaces
│   │   ├── App.tsx          # Main app with routing
│   │   └── main.tsx         # Entry point
│   ├── package.json
│   └── vite.config.ts
├── README.md
└── .gitignore
```

## API Endpoints

### Authentication
| Method | Endpoint            | Description       |
|--------|---------------------|--------------------|
| POST   | /api/auth/register  | Register new user  |
| POST   | /api/auth/login     | Login              |
| GET    | /api/auth/me        | Get current user   |
| PUT    | /api/auth/me        | Update profile     |

### Products
| Method | Endpoint               | Description          |
|--------|------------------------|----------------------|
| GET    | /api/products          | List products        |
| GET    | /api/products/:id      | Get product detail   |
| POST   | /api/products          | Create product (admin)|
| PUT    | /api/products/:id      | Update product (admin)|
| DELETE | /api/products/:id      | Delete product (admin)|

### Categories
| Method | Endpoint               | Description            |
|--------|------------------------|------------------------|
| GET    | /api/categories        | List categories        |
| POST   | /api/categories        | Create category (admin)|
| DELETE | /api/categories/:id    | Delete category (admin)|

### Cart
| Method | Endpoint          | Description        |
|--------|-------------------|--------------------|
| GET    | /api/cart          | Get cart           |
| POST   | /api/cart          | Add to cart        |
| PUT    | /api/cart/:id      | Update cart item   |
| DELETE | /api/cart/:id      | Remove cart item   |
| DELETE | /api/cart          | Clear cart         |

### Orders
| Method | Endpoint                 | Description         |
|--------|--------------------------|---------------------|
| POST   | /api/orders              | Create order        |
| GET    | /api/orders              | List orders         |
| GET    | /api/orders/:id          | Get order detail    |
| PUT    | /api/orders/:id/cancel   | Cancel order        |

### Admin
| Method | Endpoint                        | Description            |
|--------|---------------------------------|------------------------|
| GET    | /api/admin/dashboard            | Dashboard stats        |
| GET    | /api/admin/users                | List all users         |
| PUT    | /api/admin/users/:id/toggle-active | Toggle user status  |
| GET    | /api/admin/orders               | List all orders        |
| PUT    | /api/admin/orders/:id/status    | Update order status    |
| GET    | /api/admin/products             | List all products      |

## Running Tests

```bash
cd backend
pip install -e ".[dev]"
pytest -v
```

## Deployment

### Docker (Recommended)

```bash
# Backend
cd backend
docker build -t shophub-api .
docker run -p 8000:8000 shophub-api

# Frontend
cd frontend
npm run build
# Serve the dist/ folder with any static file server (nginx, etc.)
```

### Environment Variables

Create a `.env` file in the `backend/` directory:

```env
SECRET_KEY=your-super-secret-key-change-in-production
DATABASE_URL=sqlite+aiosqlite:///./ecommerce.db
DEBUG=false
CORS_ORIGINS=["https://your-frontend-domain.com"]
```

### Production Checklist
- [ ] Change `SECRET_KEY` to a secure random value
- [ ] Switch to PostgreSQL for production database
- [ ] Configure proper CORS origins
- [ ] Set up HTTPS
- [ ] Configure proper logging
- [ ] Set up database backups

## License

MIT
