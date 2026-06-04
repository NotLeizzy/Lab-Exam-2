"""
main.py
-------
PyQt6 GUI — Student Class List Manager
Covers: OOP (Student, StudentManager) + File Handling + PyQt6 UI
"""
#Fernandez, Liway P. (BSIT-8437)

import sys

# Import PyQt6 widgets needed for building the GUI
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QListWidget, QListWidgetItem,
    QMessageBox, QStatusBar, QFrame, QSizePolicy,
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont

# Import our custom OOP classes
from student import Student
from student_manager import StudentManager


# ─────────────────────────────────────────────────────────────────────────────
#  Main Window
# ─────────────────────────────────────────────────────────────────────────────

class MainWindow(QMainWindow):
    # Path to the text file used for saving/loading student records
    FILE_PATH = "class_list.txt"

    def __init__(self):
        super().__init__()
        # Create the StudentManager that handles all data operations
        self.manager = StudentManager(self.FILE_PATH)
        # Build the window layout and widgets
        self._build_ui()
        # Load any existing records from file when the app opens
        self._load_on_startup()

    # ── UI Construction ───────────────────────────────────────────────────────
    def _build_ui(self):
        """Set up the main window and arrange the two side-by-side panels."""
        self.setWindowTitle("Student Class List Manager")
        self.setMinimumSize(700, 480)
        self.resize(860, 540)

        # Create the central widget and use a horizontal layout for two panels
        central = QWidget()
        self.setCentralWidget(central)
        root_layout = QHBoxLayout(central)
        root_layout.setContentsMargins(10, 10, 10, 10)
        root_layout.setSpacing(8)

        # Add the left preview panel (takes up all remaining space)
        root_layout.addWidget(self._build_preview_panel(), stretch=1)

        # Add a vertical line between the two panels
        divider = QFrame()
        divider.setFrameShape(QFrame.Shape.VLine)
        divider.setFrameShadow(QFrame.Shadow.Sunken)
        root_layout.addWidget(divider)

        # Add the right form panel (fixed width)
        root_layout.addWidget(self._build_form_panel(), stretch=0)

        # Add the status bar at the bottom of the window
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self._set_status("Ready.")

    # ── Left: Preview panel ───────────────────────────────────────────────────
    def _build_preview_panel(self) -> QWidget:
        """Build the left panel that shows the list of all students."""
        panel = QWidget()
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(4)

        # Label above the list
        lbl = QLabel("Preview:")
        layout.addWidget(lbl)

        # List widget that displays each student on its own row
        self.preview_list = QListWidget()
        self.preview_list.setAlternatingRowColors(True)  # zebra-stripe rows
        layout.addWidget(self.preview_list)

        return panel

    # ── Right: Form panel ─────────────────────────────────────────────────────
    def _build_form_panel(self) -> QWidget:
        """Build the right panel containing input fields and action buttons."""
        panel = QWidget()
        panel.setFixedWidth(260)
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(6, 0, 0, 0)
        layout.setSpacing(6)

        # --- Input fields ---

        # Student ID field
        lbl_id = QLabel("Student ID:")
        layout.addWidget(lbl_id)
        self.id_input = QLineEdit()
        self.id_input.setPlaceholderText("e.g. 2024-00001")
        layout.addWidget(self.id_input)

        # Full name field
        lbl_name = QLabel("Name:")
        layout.addWidget(lbl_name)
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("e.g. Juan dela Cruz")
        layout.addWidget(self.name_input)

        # Course / section field
        lbl_course = QLabel("Course / Section:")
        layout.addWidget(lbl_course)
        self.course_input = QLineEdit()
        self.course_input.setPlaceholderText("e.g. BSIT 2-A")
        layout.addWidget(self.course_input)

        # Spacer to push the buttons down to the bottom of the panel
        layout.addStretch()

        # --- Action buttons (Save and Clear) ---
        btn_row = QHBoxLayout()

        # Save button: adds the student and writes to file
        self.btn_save = QPushButton("Save")
        self.btn_save.setMinimumHeight(30)
        self.btn_save.clicked.connect(self._add_and_save)
        btn_row.addWidget(self.btn_save)

        # Clear button: resets all input fields
        self.btn_clear = QPushButton("Clear")
        self.btn_clear.setMinimumHeight(30)
        self.btn_clear.clicked.connect(self._clear_inputs)
        btn_row.addWidget(self.btn_clear)

        layout.addLayout(btn_row)

        return panel

    # ── Helpers ───────────────────────────────────────────────────────────────
    def _set_status(self, message: str):
        """Display a message in the status bar at the bottom of the window."""
        self.status_bar.showMessage(f"  {message}")

    def _refresh_preview(self, students=None):
        """Clear and repopulate the preview list from the manager's data."""
        source = students if students is not None else self.manager.students
        self.preview_list.clear()
        for s in source:
            # Format each row as: Name - Course/Section - Student ID
            text = f"{s.name} - {s.course_section} - {s.student_id}"
            self.preview_list.addItem(QListWidgetItem(text))

    def _clear_inputs(self):
        """Clear all three input fields and return focus to the ID field."""
        self.id_input.clear()
        self.name_input.clear()
        self.course_input.clear()
        self.id_input.setFocus()

    # ── Slot handlers ─────────────────────────────────────────────────────────
    def _add_and_save(self):
        """Validate inputs, add the student to memory, and save to file."""
        # Read and trim whitespace from each input field
        sid    = self.id_input.text().strip()
        name   = self.name_input.text().strip()
        course = self.course_input.text().strip()

        # Reject if any field is empty
        if not sid or not name or not course:
            QMessageBox.warning(self, "Missing Fields",
                                "Please fill in all fields before saving.")
            self._set_status("All fields are required.")
            return

        try:
            # Create a Student object and add it to the manager
            student = Student(sid, name, course)
            self.manager.add_student(student)

            # Update the preview list and clear the form
            self._refresh_preview()
            self._clear_inputs()

            # Immediately write all records to the text file
            self.manager.save_to_file()
            self._set_status(f"Student '{name}' saved. "
                             f"Total: {self.manager.count()}")
        except ValueError as e:
            # Raised by StudentManager if the student ID already exists
            QMessageBox.critical(self, "Duplicate ID", str(e))
            self._set_status(str(e))

    def _load_on_startup(self):
        """Automatically load saved records when the application first opens."""
        count = self.manager.load_from_file()
        self._refresh_preview()
        if count:
            self._set_status(
                f"Loaded {count} record(s) from '{self.manager.filepath}'."
            )


# ─────────────────────────────────────────────────────────────────────────────
#  Entry point
# ─────────────────────────────────────────────────────────────────────────────

def main():
    # Create the Qt application
    app = QApplication(sys.argv)
    app.setApplicationName("Student Class List Manager")
    app.setStyle("Fusion")  # Use the cross-platform Fusion theme

    # Create and show the main window, then start the event loop
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
