from fastapi import APIRouter, Query
from typing import Literal

router = APIRouter(prefix="/api/v1/result", tags=["Result"])


@router.get("/")
def list_results(
    page: int = 1,
    size: int = Query(10, le=100),
    student_id: int | None = None,
    exam_id: int | None = None,
    is_published: bool | None = None,
    sort_by: Literal["marks", "grade", "created_at"] | None = None,
    order: Literal["asc", "desc"] = "asc",
):
    pass


@router.get("/search")
def search_results():
    pass


@router.post("/")
def create_result():
    pass


@router.get("/{result_id}")
def get_result():
    pass


@router.patch("/{result_id}")
def partial_update_result():
    pass


@router.put("/{result_id}")
def update_result():
    pass


@router.delete("/{result_id}")
def delete_result():
    pass


@router.get("/student/{student_id}")
def get_student_results():
    pass


@router.get("/exam/{exam_id}")
def get_exam_results():
    pass


@router.post("/{result_id}/publish")
def publish_result():
    pass


@router.post("/{result_id}/unpublish")
def unpublish_result():
    pass


@router.get("/{result_id}/status")
def get_result_status():
    pass


@router.get("/{result_id}/download")
def download_result(format: Literal["pdf", "csv"] = "pdf"):
    pass


@router.post("/{result_id}/recalculate")
def recalculate_result():
    pass


@router.post("/{result_id}/validate")
def validate_result():
    pass


@router.get("/exam/{exam_id}/rankings")
def get_exam_rankings():
    pass


@router.post("/bulk-upload")
def result_bulk_upload():
    pass


@router.post("/bulk-publish")
def bulk_publish_results():
    pass


@router.delete("/bulk")
def bulk_delete_results():
    pass
