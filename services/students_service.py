from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from ..models.classrooms import Classroom
from ..models.students import Student
from ..schemas.students import StudentCreate, StudentResponse


def get_all_students(db: Session):
    db_students = db.query(Student).all()
    return db_students


def create_students(db: Session, student_in: StudentCreate, path: str):
    classroom = db.query(Classroom).filter(
        Classroom.id == student_in.class_id).first()
    if not classroom:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "statusCode": 404,
                "message": "Không tìm thấy lớp học!",
                "data": None,
                "error": "ERR-CLASS-01",
                "path": path
            }
        )

    existing_student = db.query(Student).filter(
        Student.student_code == student_in.student_code).first()
    if existing_student:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "statusCode": 400,
                "message": "Mã sinh viên đã tồn tại!",
                "data": None,
                "error": "ERR-STUDENT-01",
                "path": path
            }
        )

    new_student = Student(
        student_code=student_in.student_code,
        full_name=student_in.full_name,
        email=student_in.email,
        class_id=student_in.class_id
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student
