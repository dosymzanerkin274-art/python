from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models.test import Test, TestResult
from app.schemas.test import Test as TestSchema, TestSubmit, TestResult as TestResultSchema

router = APIRouter(prefix="/tests", tags=["tests"])


@router.get("", response_model=List[TestSchema])
def get_tests(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Получить список всех тестов"""
    tests = db.query(Test).offset(skip).limit(limit).all()
    return tests


@router.get("/{test_id}", response_model=TestSchema)
def get_test(test_id: int, db: Session = Depends(get_db)):
    """Получить конкретный тест с вопросами"""
    test = db.query(Test).filter(Test.id == test_id).first()
    if not test:
        raise HTTPException(status_code=404, detail="Тест не найден")
    return test


@router.post("/result", response_model=TestResultSchema)
def submit_test_result(test_submit: TestSubmit, db: Session = Depends(get_db)):
    """Отправить результаты теста и получить оценку"""
    # Получаем тест
    test = db.query(Test).filter(Test.id == test_submit.test_id).first()
    if not test:
        raise HTTPException(status_code=404, detail="Тест не найден")
    
    # Проверяем ответы
    questions = test.questions
    correct = 0
    total = len(questions)
    
    for question in questions:
        q_id = question["id"]
        if q_id not in test_submit.answers:
            continue
        
        user_answer = test_submit.answers[q_id]
        correct_answer = question["correct_answer"]
        q_type = question["type"]
        
        # Проверка ответа в зависимости от типа вопроса
        if q_type == "single":
            if user_answer == correct_answer:
                correct += 1
        elif q_type == "multiple":
            # Сортируем списки для сравнения
            if sorted(user_answer) == sorted(correct_answer):
                correct += 1
        elif q_type == "true_false":
            if user_answer == correct_answer:
                correct += 1
    
    # Сохраняем результат
    test_result = TestResult(
        test_id=test_submit.test_id,
        correct=correct,
        total=total
    )
    db.add(test_result)
    db.commit()
    db.refresh(test_result)
    
    return test_result

