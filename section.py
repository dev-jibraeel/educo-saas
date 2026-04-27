from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/section", tags=["Section"])


@router.get("/")
def list_sections():
    pass


@router.post("/")
def create_section():
    pass


@router.get("/{section_id}")
def get_section():
    pass


@router.put("/{section_id}")
def update_section():
    pass


@router.delete("/{section_id}")
def delete_section():
    pass
