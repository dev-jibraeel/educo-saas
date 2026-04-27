from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/teacher", tags=["Teacher"])


@router.get("/")
def list_teachers():
    pass


@router.post("/")
def create_teacher():
    pass


@router.get("/{teacher_id}")
def get_teacher():
    pass


@router.put("/{teacher_id}")
def update_teacher():
    pass


@router.delete("/{teacher_id}")
def delete_teacher():
    pass


@router.get("/{teacher_id}/classes")
def get_teacher_classes():
    pass


@router.post("/{teacher_id}/assign-class")
def assign_class_to_teacher():
    pass


@router.get("/{teacher_id}/schedule")
def schedule_teacher():
    pass
