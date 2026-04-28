import logging

logger = logging.getLogger(__name__)


def supervisor_agent(state):
    logger.info("Supervisor agent finalizing response")
    outputs = state.get("agent_outputs") or []
    if outputs:
        final_response = outputs[-1][next(iter(outputs[-1]))]
    else:
        final_response = "How can I help you today?"

    return {
        "final_response": final_response,
        "supervisor_approved": True,
        "agents_called": ["supervisor"],
    }
