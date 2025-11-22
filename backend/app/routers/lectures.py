from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models.lecture import Lecture
from app.schemas.lecture import Lecture as LectureSchema, LectureCreate, LectureUpdate

router = APIRouter(prefix="/lectures", tags=["lectures"])


@router.get("", response_model=List[LectureSchema])
def get_lectures(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Получить список всех лекций"""
    lectures = db.query(Lecture).offset(skip).limit(limit).all()
    return lectures


@router.get("/{lecture_id}", response_model=LectureSchema)
def get_lecture(lecture_id: int, db: Session = Depends(get_db)):
    """Получить конкретную лекцию"""
    lecture = db.query(Lecture).filter(Lecture.id == lecture_id).first()
    if not lecture:
        raise HTTPException(status_code=404, detail="Лекция не найдена")
    return lecture


@router.post("", response_model=LectureSchema)
def create_lecture(lecture: LectureCreate, db: Session = Depends(get_db)):
    """Создать новую лекцию"""
    db_lecture = Lecture(**lecture.dict())
    db.add(db_lecture)
    db.commit()
    db.refresh(db_lecture)
    return db_lecture


@router.put("/{lecture_id}", response_model=LectureSchema)
def update_lecture(lecture_id: int, lecture: LectureUpdate, db: Session = Depends(get_db)):
    """Обновить лекцию"""
    db_lecture = db.query(Lecture).filter(Lecture.id == lecture_id).first()
    if not db_lecture:
        raise HTTPException(status_code=404, detail="Лекция не найдена")
    
    update_data = lecture.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_lecture, field, value)
    
    db.commit()
    db.refresh(db_lecture)
    return db_lecture


@router.delete("/{lecture_id}")
def delete_lecture(lecture_id: int, db: Session = Depends(get_db)):
    """Удалить лекцию"""
    db_lecture = db.query(Lecture).filter(Lecture.id == lecture_id).first()
    if not db_lecture:
        raise HTTPException(status_code=404, detail="Лекция не найдена")
    
    db.delete(db_lecture)
    db.commit()
    return {"message": "Лекция удалена"}

