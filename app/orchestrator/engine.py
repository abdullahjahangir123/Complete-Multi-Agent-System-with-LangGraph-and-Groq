import logging
from typing import Literal

from langgraph.graph import END, StateGraph
from app.database.crud import seed_products_if_empty
from app.database.db import Base, SessionLocal, engine
from app.orchestrator.state_manager import CustomerOpsState
from app.agents.router_agent import router_agent
from app.agents.context_agent import context_agent
from app.agents.support_agent import support_agent
from app.agents.sales_agent import sales_agent
from app.agents.memory_agent import memory_agent
from app.agents.supervisor_agent import supervisor_agent

logger = logging.getLogger(__name__)


def _route_after_context(state: CustomerOpsState) -> Literal["support_node", "sales_node"]:
    intent = state.get("intent")
    if intent == "sales":
        return "sales_node"
    return "support_node"


def run_graph(input_data):
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        seed_products_if_empty(db)
    finally:
        db.close()

    logger.info("Starting graph execution", extra={"session_id": input_data.get("session_id")})
    graph = StateGraph(CustomerOpsState)

    graph.add_node("router_node", router_agent)
    graph.add_node("context_node", context_agent)
    graph.add_node("support_node", support_agent)
    graph.add_node("sales_node", sales_agent)
    graph.add_node("memory_node", memory_agent)
    graph.add_node("supervisor_node", supervisor_agent)

    graph.set_entry_point("router_node")

    graph.add_edge("router_node", "context_node")
    graph.add_conditional_edges(
        "context_node",
        _route_after_context,
        {
            "support_node": "support_node",
            "sales_node": "sales_node",
        },
    )
    graph.add_edge("support_node", "memory_node")
    graph.add_edge("sales_node", "memory_node")
    graph.add_edge("memory_node", "supervisor_node")
    graph.add_edge("supervisor_node", END)

    app = graph.compile()

    state = {
        "user_id": input_data["user_id"],
        "session_id": input_data["session_id"],
        "user_message": input_data["message"],
        "conversation_history": [],
        "agents_called": [],
        "agent_outputs": [],
        "context": None,
        "intent": None,
        "final_response": None,
        "supervisor_approved": False,
        "retry_count": 0,
        "error": None,
    }

    result = app.invoke(state)
    logger.info("Graph execution completed", extra={"approved": result.get("supervisor_approved")})
    return {"response": result["final_response"]}
