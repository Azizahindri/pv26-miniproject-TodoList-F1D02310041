from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QFormLayout,
    QLabel, QLineEdit, QTextEdit, QComboBox, QDateEdit,
    QPushButton, QMessageBox, QFrame
)
from PySide6.QtCore import Qt, QDate
from PySide6.QtGui import QFont

from logic.logic import(
    add_task, edit_task, fetch_task,
    CATEGORIES, PRIORITIES, STATUSES
)


class TaskDialog(QDialog):

    def __init__(self, parent=None, task_id=None):
        super().__init__(parent)
        self.task_id = task_id
        self.result_ok = False

        self.setModal(True)
        self.setMinimumWidth(480)
        title = "Edit Task" if task_id else "Tambah Task Baru"
        self.setWindowTitle(title)

        self._build_ui(title)
        self._connect_signals()

        if task_id:
            self._load_task_data(task_id)

    def _build_ui(self, title):
        root = QVBoxLayout(self)
        root.setContentsMargins(24, 20, 24, 20)
        root.setSpacing(16)

        header = QLabel(title)
        header.setFont(QFont("Segoe UI", 16, QFont.Bold))
        header.setStyleSheet("color: #63b3ed;")
        root.addWidget(header)

        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        root.addWidget(line)

        form = QFormLayout()
        form.setSpacing(12)
        form.setLabelAlignment(Qt.AlignRight)

        self.input_title = QLineEdit()
        self.input_title.setPlaceholderText("Masukkan judul task...")
        self.input_title.setMaxLength(100)
        form.addRow("Judul *", self.input_title)

        self.input_desc = QTextEdit()
        self.input_desc.setPlaceholderText("Deskripsi singkat tentang task ini...")
        self.input_desc.setFixedHeight(80)
        form.addRow("Deskripsi", self.input_desc)

        self.input_category = QComboBox()
        self.input_category.addItems(CATEGORIES)
        form.addRow("Kategori *", self.input_category)

        self.input_priority = QComboBox()
        self.input_priority.addItems(PRIORITIES)
        self.input_priority.setCurrentIndex(1)  # default Sedang
        form.addRow("Prioritas *", self.input_priority)

        self.input_due = QDateEdit()
        self.input_due.setCalendarPopup(True)
        self.input_due.setDate(QDate.currentDate())
        self.input_due.setDisplayFormat("dd/MM/yyyy")
        form.addRow("Deadline *", self.input_due)

        self.input_status = QComboBox()
        self.input_status.addItems(STATUSES)
        form.addRow("Status *", self.input_status)

        root.addLayout(form)

        line2 = QFrame()
        line2.setFrameShape(QFrame.HLine)
        root.addWidget(line2)

        btn_row = QHBoxLayout()
        btn_row.addStretch()
        self.btn_cancel = QPushButton("Batal")
        self.btn_save = QPushButton("Simpan")
        btn_row.addWidget(self.btn_cancel)
        btn_row.addWidget(self.btn_save)
        root.addLayout(btn_row)

    def _connect_signals(self):
        self.btn_save.clicked.connect(self._on_save)
        self.btn_cancel.clicked.connect(self.reject)

    def _on_save(self):
        title = self.input_title.text()
        description = self.input_desc.toPlainText()
        category = self.input_category.currentText()
        priority = self.input_priority.currentText()
        due_date = self.input_due.date().toString("yyyy-MM-dd")
        status = self.input_status.currentText()

        if self.task_id:
            ok, errors = edit_task(
                self.task_id, title, description, category, priority, due_date, status
            )
        else:
            ok, errors = add_task(
                title, description, category, priority, due_date, status
            )

        if ok:
            self.result_ok = True
            self.accept()
        else:
            QMessageBox.warning(
                self, "Validasi Gagal",
                "Terdapat kesalahan:\n\n• " + "\n• ".join(errors)
            )

    def _load_task_data(self, task_id):
        task = fetch_task(task_id)
        if not task:
            return
        self.input_title.setText(task["title"])
        self.input_desc.setPlainText(task["description"] or "")
        idx_cat = self.input_category.findText(task["category"])
        if idx_cat >= 0:
            self.input_category.setCurrentIndex(idx_cat)
        idx_pri = self.input_priority.findText(task["priority"])
        if idx_pri >= 0:
            self.input_priority.setCurrentIndex(idx_pri)
        if task["due_date"]:
            q_date = QDate.fromString(task["due_date"], "yyyy-MM-dd")
            if q_date.isValid():
                self.input_due.setDate(q_date)
        idx_sts = self.input_status.findText(task["status"])
        if idx_sts >= 0:
            self.input_status.setCurrentIndex(idx_sts)


class AboutDialog(QDialog):

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Tentang Aplikasi")
        self.setFixedWidth(420)
        self._build_ui()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(32, 28, 32, 28)
        layout.setSpacing(12)

        title = QLabel("📋 TaskFlow ")
        title.setFont(QFont("Segoe UI", 20, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("color: #63b3ed;")
        layout.addWidget(title)

        desc = QLabel(
            "Aplikasi To-Do List modern berbasis PySide6\n"
            "dengan penyimpanan data SQLite.\n"
            "Kelola tugas Anda dengan mudah dan terstruktur."
        )
        desc.setAlignment(Qt.AlignCenter)
        desc.setWordWrap(True)
        desc.setStyleSheet("color: #a0aec0; line-height: 1.6;")
        layout.addWidget(desc)

        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        layout.addWidget(line)

        info = QLabel(
            "<b>Nama Mahasiswa :</b> Azizah Indriani Putri <br>"
            "<b>NIM &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;:</b> F1D02310041 <br>"
            "<b>Program Studi &nbsp;:</b> Teknik Informatika<br>"
            "<b>Versi Aplikasi &nbsp;&nbsp;:</b> 1.0.0"
        )
        info.setAlignment(Qt.AlignCenter)
        info.setStyleSheet("color: #e2e8f0; line-height: 1.8;")
        layout.addWidget(info)

        btn = QPushButton("Tutup")
        btn.clicked.connect(self.accept)
        layout.addWidget(btn, alignment=Qt.AlignCenter)
