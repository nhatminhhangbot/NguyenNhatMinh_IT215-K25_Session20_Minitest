from pydantic import BaseModel, Field
from .classrooms import ClassroomResponse
from typing import Optional, List


class StudentCreate(BaseModel):
    student_code: str = Field(..., min_length=3, max_length=20)
    full_name: str = Field(..., min_length=2, max_length=100)
    email: str = Field(..., min_length=1)
    class_id: int = Field(..., ge=1)


class StudentResponse(BaseModel):
    id: int
    student_code: str
    full_name: str
    email: str
    classroom: ClassroomResponse

    class Config:
        from_attributes = True


class ApiResponse(BaseModel):
    statusCode: str
    message: str
    data: Optional[List] = None
    error: Optional[str] = None
    path: str
