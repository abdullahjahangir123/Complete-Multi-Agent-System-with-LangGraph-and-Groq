import logging

logger = logging.getLogger(__name__)


def context_agent(state):
    logger.info("Context agent building request context", extra={"session_id": state["session_id"]})
    return {
        "context": {"history_found": bool(state.get("conversation_history"))},
        "agents_called": ["context"],
    }
