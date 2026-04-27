from datetime import datetime


class SoftDelete:
    deleted_at: datetime | None
    deleted_by: str | None
