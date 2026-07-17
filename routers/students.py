from fastapi import APIRouter, Depends, status, Request
from sqlalchemy.orm import Session
from ..database import get_db
from ..schemas.students import StudentCreate, StudentResponse, ApiResponse
from ..services.students_service import create_students
from typing import List

router = APIRouter(
    prefix="/students",
    tags=["Students"]
)


@router.get("/students", response_model=ApiResponse[List[StudentResponse]])
def get_students(request: Request, db: Session = Depends(get_db)):
    students = create_students.get_all_students(db)

    return ApiResponse(
        statusCode=status.HTTP_200_OK,
        message="Lấy danh sách sinh viên thành công!",
        data=students,
        error=None,
        path=request.url.path
    )


@router.post("/students", response_model=ApiResponse[StudentResponse], status_code=status.HTTP_201_CREATED)
def create_student(request: Request, student_in: StudentCreate, db: Session = Depends(get_db)):
    new_student = create_students.create_student(
        db=db, student_in=student_in, path=request.url.path)

    return ApiResponse(
        statusCode=status.HTTP_201_CREATED,
        message="Thêm mới sinh viên thành công!",
        data=new_student,
        error=None,
        path=request.url.path
    )
