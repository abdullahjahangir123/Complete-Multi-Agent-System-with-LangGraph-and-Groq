from sqlalchemy.orm import Session

from app.database import models


def get_products(db: Session):
    return db.query(models.Product).order_by(models.Product.id.asc()).all()


def seed_products_if_empty(db: Session):
    existing = db.query(models.Product.id).first()
    if existing:
        return

    db.add_all(
        [
            models.Product(
                name="iPhone",
                price=200000,
                description="Apple smartphone",
            ),
            models.Product(
                name="Samsung",
                price=150000,
                description="Samsung smartphone",
            ),
        ]
    )
    db.commit()
