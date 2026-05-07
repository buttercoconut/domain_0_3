from .api import student_router, course_router

app.include_router(student_router)
app.include_router(course_router)
