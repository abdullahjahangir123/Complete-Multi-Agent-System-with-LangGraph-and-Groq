
from fastapi import APIRouter
from app.schemas.input_schema import ChatRequest
from app.schemas.output_schema import ChatResponse
from app.orchestrator.engine import run_graph

router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    result = run_graph(req.dict())
    return ChatResponse(**result)
