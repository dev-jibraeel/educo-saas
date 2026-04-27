from datetime import date
from typing import Literal

from fastapi import APIRouter, Query

router = APIRouter(prefix="/api/v1/attendance", tags=["Attendance"])


@router.get("/")
def list_attendances(
    page: int = Query(1, ge=1),
    size: int = Query(10, le=100),
    student_id: int | None = None,
    date: date | None = None,
    sort_by: Literal["date", "created_at", "status"] = "date",
    search: str | None = None,
    status: Literal["present", "absent", "late", "excused"] | None = None,
    class_id: int | None = None,
    section_id: int | None = None,
):
    pass


@router.post("/")
def create_attendance():
    pass


@router.get("/{attendance_id}")
def get_attendance():
    pass


@router.put("/{attendance_id}")
def update_attendance():
    pass


@router.delete("/{attendance_id}")
def delete_attendance():
    pass


## Domain Action


@router.post("/mark")
def mark_attendance():
    pass


@router.post("/bulk/mark")
def bulk_mark_attendance():
    pass


## Student Specific


@router.get("/student/{student_id}")
def get_attendance_by_student_id():
    pass


@router.get("/student/{student_id}/summary")
def get_attendance_summary_by_student_id():
    pass


## Reports


@router.get("/report/daily")
def get_daily_attendance_report():
    pass


@router.get("/report/monthly")
def get_monthly_attendance_report():
    pass


@router.get("/report/student/{student_id}")
def get_attendance_report_by_student_id():
    pass


## Class Level


@router.get("/class/{class_id}")
def get_attendance_by_class_id():
    pass


@router.post("/class/{class_id}/mark")
def get_attendance_by_class_id():
    pass
