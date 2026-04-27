from abc import ABC, abstractmethod
from typing import Optional
from domain.student.entities.student import Student


class StudentRepository(ABC):

    @abstractmethod
    def save(self, student: Student) -> Student:
        pass

    @abstractmethod
    def get_by_id(self, student_id: int) -> Optional[Student]:
        pass
