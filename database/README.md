# Database

`schema.sql` is the draft Sprint 1 schema — Suppliers, Categories, Products, Product Images, Inventory, Customers, Orders, Order Items, Payments, AI Conversations, Users, Roles.

Apply it directly for local prototyping:

```bash
psql "$DATABASE_URL" -f database/schema.sql
```

Once the backend models in `backend/app/models/` are built out, switch to Alembic migrations (`database/migrations/`) instead of hand-editing `schema.sql`, so schema changes are versioned.

## Notes / open questions

- `products.overall_score` is a placeholder for the AI Product Quality Score (weighted combination of quality, popularity, trend, competition, estimated margin, demand). Weighting logic lives in the AI engine, not the DB.
- Multi-tenancy (supporting Fashion, Kopi29, Amez, campus merch, etc. as separate storefronts) isn't modeled yet — will likely need a `stores` or `tenants` table once we scope that out.
