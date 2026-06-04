"""
student.py
----------
Defines the Student class used throughout the Class List Manager.
"""
#Fernandez, Liway P. (BSIT-8437)


class Student:
    """Represents a single student with an ID, full name, and course/section."""

    def __init__(self, student_id: str, name: str, course_section: str):
        self._student_id = student_id.strip()
        self._name = name.strip()
        self._course_section = course_section.strip()

    # ── Properties ──────────────────────────────────────────────────────────
    @property
    def student_id(self) -> str:
        return self._student_id

    @student_id.setter
    def student_id(self, value: str):
        if not value.strip():
            raise ValueError("Student ID cannot be empty.")
        self._student_id = value.strip()

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str):
        if not value.strip():
            raise ValueError("Student name cannot be empty.")
        self._name = value.strip()

    @property
    def course_section(self) -> str:
        return self._course_section

    @course_section.setter
    def course_section(self, value: str):
        if not value.strip():
            raise ValueError("Course/Section cannot be empty.")
        self._course_section = value.strip()

#   Serialization helpers
    def to_file_line(self) -> str:
        """Return a pipe-delimited string for file storage."""
        return f"{self._student_id}|{self._name}|{self._course_section}"

    @classmethod
    def from_file_line(cls, line: str) -> "Student":
        """Parse a pipe-delimited line back into a Student object."""
        parts = line.strip().split("|")
        if len(parts) != 3:
            raise ValueError(f"Malformed record: '{line}'")
        return cls(*parts)

    # ── Dunder methods ───────────────────────────────────────────────────────
    def __str__(self) -> str:
        return (
            f"Student(ID={self._student_id}, "
            f"Name={self._name}, "
            f"Course/Section={self._course_section})"
        )

    def __repr__(self) -> str:
        return self.__str__()
