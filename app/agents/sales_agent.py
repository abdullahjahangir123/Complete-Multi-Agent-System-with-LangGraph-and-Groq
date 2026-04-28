import logging
from app.database.crud import get_products
from app.database.db import SessionLocal
from app.utils.company_info import load_company_info

logger = logging.getLogger(__name__)


def sales_agent(state):
    logger.info("Sales agent handling message", extra={"intent": state.get("intent")})
    company_info = load_company_info()
    company_name = company_info.get("company_name", "Our company")
    catalog = company_info.get("product_catalog", [])

    db = SessionLocal()
    try:
        products = get_products(db)
    finally:
        db.close()

    if products:
        formatted_products = ", ".join([f"{p.name} - Rs {p.price}" for p in products])
        catalog_summary = ", ".join([f"{item['name']} ({item['currency']} {item['price']})" for item in catalog])
        message = (
            f"{company_name} sales information is based on company_info.json and database inventory. "
            f"Available products from the database: {formatted_products}. "
            f"Company catalog also includes: {catalog_summary}."
        )
    else:
        catalog_summary = ", ".join([f"{item['name']} ({item['currency']} {item['price']})" for item in catalog])
        message = (
            f"{company_name} has no active database products right now. "
            f"Based on company_info.json, the product catalog includes: {catalog_summary}."
        )

    return {
        "agent_outputs": [{"sales": message}],
        "agents_called": ["sales"],
    }
