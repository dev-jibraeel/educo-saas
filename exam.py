from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/exam", tags=["Exam"])


@router.get("/")
def list_exams():
    pass


@router.post("/")
def create_exam():
    pass


@router.get("/{exam_id}")
def get_exam():
    pass


@router.put("/{exam_id}")
def update_exam():
    pass


@router.delete("/{exam_id}")
def delete_exam():
    pass
