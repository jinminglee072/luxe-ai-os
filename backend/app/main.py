from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import health, products, suppliers

app = FastAPI(
    title="LUXE AI OS API",
    description="API for the LUXE AI OS product sourcing and e-commerce platform.",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # tighten before production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router)
app.include_router(suppliers.router)
app.include_router(products.router)


@app.get("/")
def root():
    return {"service": "LUXE AI OS", "status": "running"}
