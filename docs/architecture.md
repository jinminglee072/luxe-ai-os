# Architecture Notes

## Pipeline

```
Supplier -> Product Collector -> Database -> AI Engine -> Image Processing
  -> Translation -> SEO -> Auto Publish -> Customer Service -> Orders
  -> Analytics -> Seller Dashboard
```

## AI Product Quality Score

Weighted score computed per product on import/refresh:

- Quality
- Popularity
- Trend
- Competition
- Estimated Margin
- Demand
- -> Recommended Selling Price

Stored on `products` (see `database/schema.sql`): `quality_score`, `popularity_score`, `trend_score`, `competition_score`, `estimated_margin`, `demand_score`, `overall_score`.

Scoring logic and weighting formula: TBD — design when the AI Engine module starts.

## Multi-catalog flexibility

Platform should support multiple supplier catalogs / verticals (fashion, coffee, wellness, campus merch) without a rebuild. Likely needs a tenant/store concept later — not yet in the Sprint 1 schema.

## Open decisions

- Frontend framework
- AI provider(s) for scoring + customer service (Anthropic, OpenAI, or both — config already stubbed in `backend/app/config.py`)
- Image hosting/processing pipeline
- Translation provider
