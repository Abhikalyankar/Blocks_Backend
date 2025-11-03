# BuildBazaar Backend (Django + DRF)

Production-ready backend for the BuildBazaar React/Vite frontend.

## Quick Start (Local)

1. Create & fill `.env` from `.env.example`
2. Create a virtualenv and install requirements:
   ```bash
   python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. Run Postgres (Docker recommended) or use your own.
4. Migrate & load seed:
   ```bash
   python manage.py migrate
   python manage.py loaddata fixtures/categories.json fixtures/brands.json fixtures/products.json fixtures/vendors.json fixtures/professionals.json
   ```
5. Create a superuser:
   ```bash
   python manage.py createsuperuser
   ```
6. Start server:
   ```bash
   python manage.py runserver 0.0.0.0:8000
   ```

## API Highlights

- Auth (JWT): 
  - `POST /api/auth/register/` {username,email,password}
  - `POST /api/auth/token/` {username,password}
  - `GET /api/auth/me/` (Bearer token)

- Catalog:
  - `GET /api/catalog/categories/`
  - `GET /api/catalog/brands/`
  - `GET /api/catalog/products/?category=cement&min_price=0&max_price=5000&search=Royale&ordering=price`
  - `GET /api/catalog/products/featured/`

- Vendors/Professionals:
  - `GET /api/vendors/`
  - `GET /api/vendors/professionals/?category=architecture`

- Orders (requires auth):
  - `GET /api/orders/my/`
  - `GET/POST /api/orders/addresses/`

- Support:
  - `POST /api/support/contact/`

## CORS
Set `CORS_ALLOWED_ORIGINS` in `.env` to your Vite dev URL (e.g., `http://localhost:5173`).

## Swagger
- Docs at `/api/docs` and schema at `/api/schema`.

## Docker
- `docker compose up --build` (first time)
- After containers are up, the web service automatically migrates and loads seed data.


## New Endpoints (v2)
- Marketing:
  - `POST /api/marketing/subscribe/` { email, source? }
- Services:
  - `GET /api/services/` (search/order by `price`, `rating`, `projects`; filter `category`, `verified`)
  - `GET /api/services/<id>/`
- Vendors/Professionals:
  - `GET /api/vendors/professionals/` (search, ordering; filter by `category`, `type`)
  - `GET /api/vendors/professionals/<id>/`
- Public Stats:
  - `GET /api/stats/overview/` → { suppliers, contractors, orders_value, states }
