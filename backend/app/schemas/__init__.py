from app.schemas.lecture import Lecture, LectureCreate, LectureUpdate
from app.schemas.test import Test, TestCreate, TestResult, TestResultCreate, TestSubmit
from app.schemas.compiler import CompilerRequest, CompilerResponse
from app.schemas.video import Video, VideoCreate

__all__ = [
    "Lecture", "LectureCreate", "LectureUpdate",
    "Test", "TestCreate", "TestResult", "TestResultCreate", "TestSubmit",
    "CompilerRequest", "CompilerResponse",
    "Video", "VideoCreate"
]

