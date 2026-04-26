from typing import Literal

from fastapi import APIRouter, Query

router = APIRouter(prefix="/api/v1/students", tags=["Student"])


@router.get("/")
def list_students(
    page: int = Query(1, ge=1),
    size: int = Query(10, le=100),
    search: str | None = None,
    status: Literal[
        "active", "inactive", "graduated", "suspend", "transfer"
    ] = "active",
    class_id: int | None = None,
    section_id: int | None = None,
):
    pass


@router.post("/")
def create_student():
    pass


@router.get("/{student_id}")
def get_student():
    pass


@router.patch("/{student_id}")
def partial_update_student():
    pass


@router.put("/{student_id}")
def update_student():
    pass


@router.delete("/{student_id}")
def delete_student():
    pass


@router.post("/{student_id}/restore")
def restore_deleted_student():
    pass


@router.delete("/{student_id}/force")
def force_delete_student():
    pass


@router.get("/{student_id}/timeline")
def get_student_timeline():
    pass


@router.post("/{student_id}/assign-section")
def assign_section_to_student():
    pass


@router.post("/{student_id}/promote")
def promote_student():
    pass


## Guardian


@router.get("/{student_id}/guardians")
def get_student_guardians():
    pass


@router.get("/{student_id}/guardians/{guardian_id}")
def get_student_guardian_by_id():
    pass


@router.post("/{student_id}/guardians")
def create_student_guardian():
    pass


@router.put("/{student_id}/guardians/{guardian_id}")
def update_student_guardian():
    pass


@router.delete("/{student_id}/guardians/{guardian_id}")
def delete_student_guardian():
    pass


## Attendance


@router.get("/{student_id}/attendance")
def get_student_attendance():
    pass


@router.post("/{student_id}/attendance")
def create_student_attendance():
    pass


@router.put("/{student_id}/attendance/{attendance_id}")
def update_student_attendance():
    pass


@router.delete("/{student_id}/attendance/{attendance_id}")
def delete_student_attendance():
    pass


## Fees


@router.get("/{student_id}/fees")
def list_student_fees():
    pass


@router.get("/{student_id}/fees/{fee_id}")
def get_student_fee(fee_id: int):
    pass


@router.get("/{student_id}/fees/outstanding")
def get_student_outstanding_fees():
    pass


@router.get("/{student_id}/fees/history")
def get_student_fees_history():
    pass


@router.post("/{student_id}/fees/pay")
def pay_student_fees():
    pass


@router.post("/{student_id}/fees/waive")
def waive_student_fees():
    pass


@router.post("/{student_id}/fees/refund")
def refund_student_fees():
    pass


## Exam


@router.get("/{student_id}/exams")
def get_student_exams():
    pass


@router.post("/{student_id}/exams/register")
def register_student_exams():
    pass


@router.post("/{student_id}/exams/unregister")
def unregister_student_exams():
    pass


## Class and Section History


@router.get("/{student_id}/class-history")
def get_student_class_history():
    pass


@router.get("/{student_id}/section-history")
def get_student_section_history():
    pass


## Student Life cycle


@router.post("/{student_id}/activate")
def activate_student():
    pass


@router.post("/{student_id}/deactivate")
def deactivate_student():
    pass


@router.post("/{student_id}/suspend")
def suspend_student():
    pass


@router.post("/{student_id}/graduate")
def graduate_student():
    pass


@router.post("/{student_id}/transfer")
def transfer_student():
    pass


## Academic Relation


@router.get("/{student_id}/results")
def get_student_results():
    pass


@router.get("/{student_id}/results/{result_id}")
def get_student_result():
    pass


## Documents


@router.get("/{student_id}/documents")
def get_student_documents():
    pass


@router.post("/{student_id}/documents")
def upload_student_documents():
    pass


@router.delete("/{student_id}/documents/{doc_id}")
def delete_student_document(doc_id: int):
    pass


## Search


@router.get("/search")
def search_students_with_query(q: str):
    pass


@router.get("/advanced-search")
def advanced_student_search():
    pass


## Audit Logs


@router.get("/{student_id}/activities")
def get_student_activities():
    pass


@router.get("/{student_id}/audit-logs")
def get_student_audit_logs():
    pass


## Heath and Profile


@router.get("/{student_id}/health")
def get_student_health_info():
    pass


@router.put("/{student_id}/health")
def update_student_health_info():
    pass


@router.get("/{student_id}/profile")
def get_student_profile_info():
    pass


@router.put("/{student_id}/profile")
def update_student_profile_info():
    pass


## Bulk Operations


@router.post("/bulk")
def create_bulk_students():
    pass


@router.post("/bulk-promote")
def promote_bulk_students():
    pass


@router.post("/bulk-assign-section")
def assign_bulk_section_to_students():
    pass


@router.delete("/bulk")
def students_bulk_delete():
    pass
