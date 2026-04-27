from dataclasses import dataclass
from datetime import datetime, date, timezone
from domain.attendance.enums.attendance_enum import AttendanceStatus
from domain.attendance.enums.attendance_source_enum import AttendanceSource


@dataclass
class Attendance:
    id: int

    student_id: int
    attendance_date: date
    status: AttendanceStatus  # PRESENT / ABSENT / LATE

    remarks: str | None
    marked_at: datetime | None
    classroom_id: int
    source: AttendanceSource

    created_by: str
    updated_by: str

    created_at: datetime
    updated_at: datetime

    deleted_at: datetime | None
    deleted_by: str | None

    # -------------------------
    # Business Methods
    # -------------------------

    def mark_present(self, performed_by: str):
        self._mark(AttendanceStatus.PRESENT, performed_by)

    def mark_absent(self, performed_by: str):
        self._mark(AttendanceStatus.ABSENT, performed_by)

    def mark_late(self, performed_by: str):
        self._mark(AttendanceStatus.LATE, performed_by)

    def add_remark(self, remark: str, performed_by: str):
        self._ensure_not_deleted()

        self.remarks = remark
        self._audit(performed_by)

    def soft_delete(self, performed_by: str):
        self._ensure_not_deleted()

        self.deleted_at = datetime.now(timezone.utc)
        self.deleted_by = performed_by
        self._audit(performed_by)

    # -------------------------
    # Internal Helpers
    # -------------------------

    def _audit(self, performed_by: str):
        self.updated_by = performed_by
        self.updated_at = datetime.now(timezone.utc)

    def _ensure_valid_date(self):
        if self.attendance_date > date.today():
            raise ValueError("Attendance date cannot be in the future")

    def _ensure_not_deleted(self):
        if self.deleted_at is not None:
            raise ValueError("Operation not allowed on deleted attendance")

    def _mark(self, status: AttendanceStatus, performed_by: str):
        self._ensure_not_deleted()
        self._ensure_valid_date()

        if self.status == status:
            raise ValueError(f"Already marked as {status.value}")

        self.status = status
        self.marked_at = datetime.now(timezone.utc)
        self._audit(performed_by)
