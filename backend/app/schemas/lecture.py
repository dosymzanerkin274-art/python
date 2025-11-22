from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class LectureBase(BaseModel):
    title: str
    content: str
    video_url: Optional[str] = None


class LectureCreate(LectureBase):
    pass


class LectureUpdate(LectureBase):
    title: Optional[str] = None
    content: Optional[str] = None
    video_url: Optional[str] = None


class Lecture(LectureBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

