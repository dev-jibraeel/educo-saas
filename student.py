from fastapi import APIRouter

router = APIRouter(prefix="api/v1/student", tags=["Auth"])


@router.get("/")
def list_students():
    pass


@router.post("/")
def create_student():
    pass


@router.get("/{student_id}")
def get_student():
    pass


@router.put("/{student_id}")
def update_student():
    pass


@router.delete("/{student_id}")
def delete_student():
    pass
