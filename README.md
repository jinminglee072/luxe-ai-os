# LUXE AI OS

An AI-driven product sourcing and e-commerce operations platform. LUXE takes a supplier catalog, scores products for viability, and automates the pipeline from import to publish to customer service.

## Vision

```
Supplier
  -> Product Collector
  -> Database
  -> AI Engine
  -> Image Processing
  -> Translation
  -> SEO
  -> Auto Publish
  -> Customer Service
  -> Orders
  -> Analytics
  -> Seller Dashboard
```

LUXE is designed to be catalog-agnostic — the same platform can run fashion, coffee, wellness, campus merchandise, or any authorized supplier catalog.

## AI Product Quality Score

Every imported product is scored across:

- Quality
- Popularity
- Trend
- Competition
- Estimated Margin
- Demand
- Recommended Selling Price

The goal is to help decide *what's worth selling*, not just import everything.

## Project Structure

```
luxe-ai-os/
  backend/       FastAPI application (API, business logic, AI integrations)
  frontend/      Seller dashboard (TBD: framework choice)
  docs/          Architecture notes, ADRs, specs
  docker/        docker-compose and container configs for local dev
  automation/    Scrapers, import jobs, scheduled tasks
  database/      Schema, migrations, seed data
```

## Core Data Model (planned)

Suppliers, Products, Categories, Product Images, Inventory, Customers, Orders, Payments, AI Conversations, Users, Roles.

See `database/schema.sql` for the current draft schema.

## Tech Stack

- **Backend:** Python, FastAPI
- **Database:** PostgreSQL (Supabase)
- **Frontend:** TBD
- **Infra:** Docker Desktop for local dev

## Getting Started

```bash
# clone
git clone <your-repo-url> luxe-ai-os
cd luxe-ai-os

# backend setup
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# run locally with Docker
cd ../docker
docker compose up --build
```

API will be available at `http://localhost:8000`. Interactive docs at `http://localhost:8000/docs`.

## Status

Sprint 0 (environment setup) — complete.
Sprint 1 (foundation: repo, structure, database, backend skeleton) — in progress.
