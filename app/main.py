import logging
from fastapi import FastAPI
from app.database.crud import seed_products_if_empty
from app.database.db import Base, SessionLocal, engine
from app.database import models  # noqa: F401
from app.router import router

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s [%(name)s] %(message)s",
)
logger = logging.getLogger(__name__)

app = FastAPI(title="Customer Ops API")


@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        seed_products_if_empty(db)
        logger.info("Database initialized and seeded if required")
    finally:
        db.close()


app.include_router(router, prefix="/api")
