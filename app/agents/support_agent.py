import logging
from app.utils.company_info import load_company_info

logger = logging.getLogger(__name__)


def support_agent(state):
    logger.info("Support agent handling message", extra={"intent": state.get("intent")})
    company_info = load_company_info()
    company_name = company_info.get("company_name", "Our company")
    refund_policy = company_info.get("refund_policy", "Our refund policy is available upon request.")
    contact = company_info.get("contact_details", {})
    contact_email = contact.get("email", "support@example.com")
    contact_phone = contact.get("phone", "N/A")

    message = (
        f"{company_name} support is reviewing your request. "
        f"Refund policy: {refund_policy} "
        f"For further assistance, contact us at {contact_email} or {contact_phone}."
    )

    return {
        "agent_outputs": [{"support": message}],
        "agents_called": ["support"],
    }
