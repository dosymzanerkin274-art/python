from fastapi import APIRouter, HTTPException
from app.schemas.compiler import CompilerRequest, CompilerResponse
from app.services.compiler import run_python_code

router = APIRouter(prefix="/compiler", tags=["compiler"])


@router.post("/run", response_model=CompilerResponse)
def run_code(request: CompilerRequest):
    """Выполнить Python код в безопасном окружении"""
    if not request.code or not request.code.strip():
        raise HTTPException(status_code=400, detail="Код не может быть пустым")
    
    result = run_python_code(request.code)
    return result

