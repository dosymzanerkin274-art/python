from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List, Dict, Any


class Question(BaseModel):
    id: int
    text: str
    type: str  # "single", "multiple", "true_false"
    options: List[str]
    correct_answer: Any  # int, List[int], or bool


class TestBase(BaseModel):
    title: str
    lecture_id: Optional[int] = None
    questions: List[Question]


class TestCreate(TestBase):
    pass


class Test(TestBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class TestSubmit(BaseModel):
    test_id: int
    answers: Dict[int, Any]  # question_id -> answer


class TestResultCreate(BaseModel):
    test_id: int
    correct: int
    total: int


class TestResult(TestResultCreate):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

