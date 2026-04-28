import logging

logger = logging.getLogger(__name__)


def memory_agent(state):
    logger.info("Memory agent persisting conversation turn")
    return {
        "conversation_history": [{"user": state["user_message"]}],
        "agents_called": ["memory"],
    }
