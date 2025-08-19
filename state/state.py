from typing import Optional
from pydantic import BaseModel


class AgentState(BaseModel):
    pdf_text:Optional[str] = None
    summary:Optional[str] = None