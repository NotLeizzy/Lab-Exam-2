"""
student_manager.py
------------------
Manager class that handles a collection of Student objects and all
file-based persistence.
"""
#Fernandez, Liway P. (BSIT-8437)

import os
from typing import List, Optional
from student import Student


class StudentManager:
    """
    Manages a list of Student objects.

    Responsibilities:
    - CRUD operations on the in-memory student list
    - Writing all records to a text file
    - Reading / loading records from a text file
    """

    DEFAULT_FILE = "class_list.txt"

    def __init__(self, filepath: str = DEFAULT_FILE):
        self._filepath: str = filepath
        self._students: List[Student] = []

    # ── Properties ──────────────────────────────────────────────────────────
    @property
    def students(self) -> List[Student]:
        """Return a shallow copy so the internal list stays protected."""
        return list(self._students)

    @property
    def filepath(self) -> str:
        return self._filepath

    @filepath.setter
    def filepath(self, value: str):
        self._filepath = value

    # ── CRUD ─────────────────────────────────────────────────────────────────
    def add_student(self, student: Student) -> None:
        """Add a student; raises ValueError if ID already exists."""
        if self.find_by_id(student.student_id) is not None:
            raise ValueError(
                f"A student with ID '{student.student_id}' already exists."
            )
        self._students.append(student)

    def remove_student(self, student_id: str) -> bool:
        """Remove a student by ID. Returns True if found and removed."""
        student = self.find_by_id(student_id)
        if student:
            self._students.remove(student)
            return True
        return False

    def find_by_id(self, student_id: str) -> Optional[Student]:
        """Return the Student with the given ID, or None."""
        for s in self._students:
            if s.student_id == student_id:
                return s
        return None

    def clear(self) -> None:
        """Remove all students from memory."""
        self._students.clear()

    def count(self) -> int:
        return len(self._students)

    # ── File Handling ─────────────────────────────────────────────────────────
    def save_to_file(self) -> None:
        """
        Write all student records to the text file.
        Format per line:  student_id|name|course_section
        """
        with open(self._filepath, "w", encoding="utf-8") as f:
            f.write("# Class List — Student Records\n")
            f.write("# Format: ID|Name|Course/Section\n")
            for student in self._students:
                f.write(student.to_file_line() + "\n")

    def load_from_file(self) -> int:
        """
        Read student records from the text file into memory.
        Returns the number of records loaded.
        Clears the current list before loading.
        """
        if not os.path.exists(self._filepath):
            return 0

        self._students.clear()
        loaded = 0
        with open(self._filepath, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                try:
                    student = Student.from_file_line(line)
                    self._students.append(student)
                    loaded += 1
                except ValueError:
                    pass
        return loaded

    # ── Dunder Methods ────────────────────────────────────────────────────────
    def __len__(self) -> int:
        return len(self._students)

    def __iter__(self):
        return iter(self._students)

    def __repr__(self) -> str:
        return f"StudentManager(count={len(self._students)}, file='{self._filepath}')"
