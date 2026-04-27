from enum import Enum


class AttendanceSource(str, Enum):
    MANUAL = "manual"
    BIOMETRIC = "biometric"
    SYSTEM = "system"
