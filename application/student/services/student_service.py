from domain.student.entities.student import Student
from domain.student.repositories.student_repository import StudentRepository


class StudentService:
    def __init__(self, repo: StudentRepository):
        self.repo = repo

    def create_student(self, name: str, email: str, phone: str) -> Student:
        pass

    def activate_student(self, student_id: int) -> Student:
        pass

    def inactivate_student(self, student_id: int) -> Student:
        pass

    def suspend_student(self, student_id: int) -> Student:
        pass

    def transfer_student(self, student_id: int, new_classroom: str) -> Student:
        pass

    def graduate_student(self, student_id: int) -> Student:
        pass
