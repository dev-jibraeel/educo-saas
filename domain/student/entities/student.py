from dataclasses import dataclass
from datetime import datetime, timezone
from domain.student.enums.student_enum import StudentStatus


@dataclass
class Student:
    id: int
    name: str
    email: str
    phone: str

    address: str
    status: StudentStatus

    created_by: str
    updated_by: str

    created_at: datetime
    updated_at: datetime

    deleted_at: datetime | None
    deleted_by: str | None

    def activate(self, performed_by: str):
        self._ensure_not_graduated()

        if self.status == StudentStatus.ACTIVE:
            raise ValueError("Student is already active")

        self.status = StudentStatus.ACTIVE
        self._audit(performed_by)

    def deactivate(self, performed_by: str):
        self._ensure_not_graduated()

        if self.status == StudentStatus.INACTIVE:
            raise ValueError("Student is already deactive")

        self.status = StudentStatus.INACTIVE
        self._audit(performed_by)

    def suspend(self, performed_by: str):
        self._ensure_not_graduated()

        if self.status == StudentStatus.SUSPENDED:
            raise ValueError("Student is already suspend")

        self.status = StudentStatus.SUSPENDED
        self._audit(performed_by)

    def transfer(self, performed_by: str):
        self._ensure_not_graduated()

        if self.status == StudentStatus.TRANSFERRED:
            raise ValueError("Student is already transferred")

        self.status = StudentStatus.TRANSFERRED
        self._audit(performed_by)

    def graduate(self, performed_by: str):
        if self.status == StudentStatus.GRADUATED:
            raise ValueError("Student is already graduated")

        self.status = StudentStatus.GRADUATED
        self._soft_delete(performed_by)
        self._audit(performed_by)

    # -------------------------
    # Internal Helper
    # -------------------------

    def _audit(self, performed_by: str):
        self.updated_by = performed_by
        self.updated_at = datetime.now(timezone.utc)

    def _soft_delete(self, performed_by: str):
        self.deleted_at = datetime.now(timezone.utc)
        self.deleted_by = performed_by

    def _ensure_not_graduated(self):
        if self.status == StudentStatus.GRADUATED:
            raise ValueError("Operation not allowed for graduated student")
