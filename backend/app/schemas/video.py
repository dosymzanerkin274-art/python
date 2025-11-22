from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class VideoBase(BaseModel):
    title: str
    url: str
    lecture_id: Optional[int] = None
    description: Optional[str] = None


class VideoCreate(VideoBase):
    pass


class Video(VideoBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

