from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/class", tags=["Class"])


@router.get("/")
def list_classes():
    pass


@router.post("/")
def create_class():
    pass


@router.get("/{class_id}")
def get_class():
    pass


@router.put("/{class_id}")
def update_class():
    pass


@router.delete("/{class_id}")
def delete_class():
    pass
