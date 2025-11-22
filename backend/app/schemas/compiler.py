from pydantic import BaseModel
from typing import Optional


class CompilerRequest(BaseModel):
    code: str


class CompilerResponse(BaseModel):
    output: str
    error: Optional[str] = None

