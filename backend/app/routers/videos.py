from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models.video import Video
from app.schemas.video import Video as VideoSchema, VideoCreate

router = APIRouter(prefix="/videos", tags=["videos"])


@router.get("", response_model=List[VideoSchema])
def get_videos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Получить список всех видео"""
    videos = db.query(Video).offset(skip).limit(limit).all()
    return videos


@router.get("/{video_id}", response_model=VideoSchema)
def get_video(video_id: int, db: Session = Depends(get_db)):
    """Получить конкретное видео"""
    video = db.query(Video).filter(Video.id == video_id).first()
    if not video:
        raise HTTPException(status_code=404, detail="Видео не найдено")
    return video


@router.post("", response_model=VideoSchema)
def create_video(video: VideoCreate, db: Session = Depends(get_db)):
    """Создать новое видео"""
    db_video = Video(**video.dict())
    db.add(db_video)
    db.commit()
    db.refresh(db_video)
    return db_video

