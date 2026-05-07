from fastapi import APIRouter, HTTPException
from typing import List
from ..models.course import Course

router = APIRouter(prefix="/courses", tags=["courses"])

# Reuse courses_db from student router
from .student import courses_db

@router.get("/", response_model=List[Course])
async def list_courses():
    return list(courses_db.values())
