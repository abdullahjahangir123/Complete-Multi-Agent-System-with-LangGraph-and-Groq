import json
import logging

from app.services.llm_service import call_llm

logger = logging.getLogger(__name__)


def _rule_based_intent(msg: str) -> str:
    if any(keyword in msg for keyword in ["buy", "price", "product", "products", "catalog"]):
        return "sales"
    if any(keyword in msg for keyword in ["refund", "complaint", "support", "issue", "problem"]):
        return "support"
    return "general"


def router_agent(state):
    user_message = state["user_message"].strip()
    prompt = (
        "You are a routing engine that classifies customer messages into exactly one intent: sales, support, or general. "
        "Always return valid JSON only, with a single field named intent. "
        "Do not include markdown, explanation, or additional text. "
        f"Example output: {{\"intent\": \"sales\"}}\n"
        f"User message: {user_message}"
    )

    intent = "general"
    try:
        raw_response = call_llm(prompt)
        logger.info("Router LLM raw output: %s", raw_response)
        parsed = None
        for line in raw_response.splitlines():
            candidate = line.strip()
            if candidate.startswith("{") and candidate.endswith("}"):
                parsed = json.loads(candidate)
                break
        if parsed is None:
            parsed = json.loads(raw_response)

        intent = parsed.get("intent", "general").lower()
        if intent not in {"sales", "support", "general"}:
            raise ValueError("Invalid intent")
    except Exception as exc:
        logger.warning("Groq routing failed, using fallback intent classifier: %s", exc)
        intent = _rule_based_intent(user_message)

    logger.info("Router classified request", extra={"intent": intent})
    return {
        "intent": intent,
        "agents_called": ["router"],
    }
