
from typing import TypedDict, List, Optional
from typing_extensions import Annotated
from operator import add

class CustomerOpsState(TypedDict):
    user_id: str
    session_id: str
    user_message: str
    conversation_history: Annotated[List[dict], add]
    context: Optional[dict]
    intent: Optional[str]
    agents_called: Annotated[List[str], add]
    agent_outputs: Annotated[List[dict], add]
    final_response: Optional[str]
    supervisor_approved: bool
    retry_count: int
    error: Optional[str]
