from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QLabel, QPushButton, QTableWidget, QTableWidgetItem,
    QHeaderView, QMenuBar, QStatusBar, QGroupBox,
    QComboBox, QLineEdit, QMessageBox, QFrame, QSizePolicy
)
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QAction, QFont, QColor

from logic.logic import fetch_tasks, fetch_statistics, remove_task, CATEGORIES, PRIORITIES, STATUSES
from ui.dialogs import TaskDialog, AboutDialog

NAMA  = "Azizah Indriani Putri"
NIM   = "F1D02310041"

PRIORITY_COLORS = {
    "Rendah":   "#68d391",
    "Sedang":   "#63b3ed",
    "Tinggi":   "#f6ad55",
    "Mendesak": "#fc8181",
}
STATUS_COLORS = {
    "Selesai":        "#68d391",
    "Sedang Berjalan":"#f6ad55",
    "Belum Dikerjakan":  "#fc8181",
}


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("TaskFlow — To-Do List")
        self.setMinimumSize(1000, 660)
        self._build_menu()
        self._build_central()
        self._build_statusbar()
        self._refresh_table()

    def _build_menu(self):
        menubar = self.menuBar()

        file_menu = menubar.addMenu("File")
        act_tambah = QAction("➕  Tambah Task Baru", self)
        act_tambah.setShortcut("Ctrl+N")
        act_tambah.triggered.connect(self._on_tambah)
        act_keluar = QAction("🚪  Keluar", self)
        act_keluar.setShortcut("Ctrl+Q")
        act_keluar.triggered.connect(self.close)
        file_menu.addAction(act_tambah)
        file_menu.addSeparator()
        file_menu.addAction(act_keluar)

        data_menu = menubar.addMenu("Data")
        act_refresh = QAction("🔄  Refresh", self)
        act_refresh.setShortcut("F5")
        act_refresh.triggered.connect(self._refresh_table)
        act_hapus = QAction("🗑  Hapus Task", self)
        act_hapus.triggered.connect(self._on_hapus)
        data_menu.addAction(act_refresh)
        data_menu.addSeparator()
        data_menu.addAction(act_hapus)

        help_menu = menubar.addMenu("Bantuan")
        act_about = QAction("ℹ  Tentang Aplikasi", self)
        act_about.triggered.connect(self._on_about)
        help_menu.addAction(act_about)

    def _build_central(self):
        central = QWidget()
        self.setCentralWidget(central)
        root = QVBoxLayout(central)
        root.setContentsMargins(16, 12, 16, 8)
        root.setSpacing(10)

        root.addLayout(self._build_header())
        root.addLayout(self._build_stats())
        root.addLayout(self._build_filter_bar())
        root.addWidget(self._build_table(), stretch=1)
        root.addLayout(self._build_action_buttons())
        root.addWidget(self._build_identitas())

    def _build_header(self):
        hl = QHBoxLayout()
        lbl_title = QLabel("📋 TaskFlow ")
        lbl_title.setObjectName("labelTitle")
        lbl_sub = QLabel("Kelola tugas Anda dengan efisien")
        lbl_sub.setObjectName("labelSubtitle")
        v = QVBoxLayout()
        v.addWidget(lbl_title)
        v.addWidget(lbl_sub)
        hl.addLayout(v)
        hl.addStretch()
        btn_tambah = QPushButton("＋  Tambah Task")
        btn_tambah.setObjectName("btnTambah")
        btn_tambah.setToolTip("Tambah task baru (Ctrl+N)")
        btn_tambah.clicked.connect(self._on_tambah)
        hl.addWidget(btn_tambah)
        return hl

    def _build_stats(self):
        self.stat_total   = QLabel("Total\n—")
        self.stat_selesai = QLabel("Selesai\n—")
        self.stat_berjalan= QLabel("Berjalan\n—")
        self.stat_belum   = QLabel("Belum Dikerjakan\n—")

        self.stat_total.setObjectName("statTotal")
        self.stat_selesai.setObjectName("statSelesai")
        self.stat_berjalan.setObjectName("statBerjalan")
        self.stat_belum.setObjectName("statBelum")

        for lbl in [self.stat_total, self.stat_selesai, self.stat_berjalan, self.stat_belum]:
            lbl.setAlignment(Qt.AlignCenter)

        hl = QHBoxLayout()
        hl.setSpacing(10)
        for lbl in [self.stat_total, self.stat_selesai, self.stat_berjalan, self.stat_belum]:
            hl.addWidget(lbl)
        return hl

    def _build_filter_bar(self):
        group = QGroupBox("Filter & Cari")
        gl = QGridLayout(group)
        gl.setSpacing(8)

        lbl_search = QLabel("Cari:")
        self.input_search = QLineEdit()
        self.input_search.setPlaceholderText("Ketik untuk mencari judul...")
        self.input_search.textChanged.connect(self._on_filter_changed)

        lbl_status = QLabel("Status:")
        self.combo_status = QComboBox()
        self.combo_status.addItems(["Semua"] + STATUSES)
        self.combo_status.currentIndexChanged.connect(self._on_filter_changed)

        lbl_cat = QLabel("Kategori:")
        self.combo_category = QComboBox()
        self.combo_category.addItems(["Semua"] + CATEGORIES)
        self.combo_category.currentIndexChanged.connect(self._on_filter_changed)

        lbl_pri = QLabel("Prioritas:")
        self.combo_priority = QComboBox()
        self.combo_priority.addItems(["Semua"] + PRIORITIES)
        self.combo_priority.currentIndexChanged.connect(self._on_filter_changed)

        btn_reset = QPushButton("Reset Filter")
        btn_reset.setObjectName("btnReset")
        btn_reset.clicked.connect(self._on_reset_filter)

        gl.addWidget(lbl_search,          0, 0)
        gl.addWidget(self.input_search,   0, 1, 1, 3)
        gl.addWidget(lbl_status,          1, 0)
        gl.addWidget(self.combo_status,   1, 1)
        gl.addWidget(lbl_cat,             1, 2)
        gl.addWidget(self.combo_category, 1, 3)
        gl.addWidget(lbl_pri,             2, 0)
        gl.addWidget(self.combo_priority, 2, 1)
        gl.addWidget(btn_reset,           2, 3, alignment=Qt.AlignRight)

        hl = QHBoxLayout()
        hl.addWidget(group)
        return hl

    def _build_table(self):
        self.table = QTableWidget()
        self.table.setColumnCount(8)
        self.table.setHorizontalHeaderLabels([
            "ID", "Judul", "Kategori", "Prioritas", "Deadline", "Status", "Dibuat", "Deskripsi"
        ])
        self.table.setAlternatingRowColors(True)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.verticalHeader().setVisible(False)
        self.table.horizontalHeader().setSectionResizeMode(1, QHeaderView.Stretch)
        self.table.horizontalHeader().setSectionResizeMode(7, QHeaderView.Stretch)
        self.table.setColumnWidth(0, 40)
        self.table.setColumnWidth(2, 90)
        self.table.setColumnWidth(3, 90)
        self.table.setColumnWidth(4, 90)
        self.table.setColumnWidth(5, 120)
        self.table.setColumnWidth(6, 130)
        self.table.doubleClicked.connect(self._on_edit)
        return self.table

    def _build_action_buttons(self):
        hl = QHBoxLayout()
        btn_edit = QPushButton("✏  Edit")
        btn_edit.setObjectName("btnEdit")
        btn_edit.setToolTip("Edit task terpilih")
        btn_edit.clicked.connect(self._on_edit)

        btn_hapus = QPushButton("🗑  Hapus")
        btn_hapus.setObjectName("btnHapus")
        btn_hapus.setToolTip("Hapus task terpilih")
        btn_hapus.clicked.connect(self._on_hapus)

        btn_refresh = QPushButton("🔄  Refresh")
        btn_refresh.clicked.connect(self._refresh_table)

        hl.addStretch()
        hl.addWidget(btn_refresh)
        hl.addWidget(btn_edit)
        hl.addWidget(btn_hapus)
        return hl

    def _build_identitas(self):
        """Label identitas mahasiswa — tidak dapat diedit."""
        lbl = QLabel(f"👤  {NAMA}   |   NIM: {NIM}   |   TaskFlow v1.0")
        lbl.setObjectName("labelIdentitas")
        lbl.setAlignment(Qt.AlignCenter)
        return lbl

    def _build_statusbar(self):
        self.statusBar().showMessage("Siap  •  Selamat datang di TaskFlow ")

    def _on_tambah(self):
        dlg = TaskDialog(self)
        dlg.exec()
        if dlg.result_ok:
            self._refresh_table()
            self.statusBar().showMessage("✅  Task baru berhasil ditambahkan.")

    def _on_edit(self):
        task_id = self._selected_task_id()
        if task_id is None:
            QMessageBox.information(self, "Info", "Pilih task yang ingin diedit terlebih dahulu.")
            return
        dlg = TaskDialog(self, task_id=task_id)
        dlg.exec()
        if dlg.result_ok:
            self._refresh_table()
            self.statusBar().showMessage("✏️  Task berhasil diperbarui.")

    def _on_hapus(self):
        task_id = self._selected_task_id()
        if task_id is None:
            QMessageBox.information(self, "Info", "Pilih task yang ingin dihapus terlebih dahulu.")
            return

        reply = QMessageBox.question(
            self,
            "Konfirmasi Hapus",
            f"Apakah Anda yakin ingin menghapus task ini?\n\nTindakan ini tidak dapat dibatalkan.",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            remove_task(task_id)
            self._refresh_table()
            self.statusBar().showMessage("🗑️  Task berhasil dihapus.")

    def _on_about(self):
        dlg = AboutDialog(self)
        dlg.exec()

    def _on_filter_changed(self):
        self._refresh_table()

    def _on_reset_filter(self):
        self.input_search.clear()
        self.combo_status.setCurrentIndex(0)
        self.combo_category.setCurrentIndex(0)
        self.combo_priority.setCurrentIndex(0)
        self._refresh_table()

    def _refresh_table(self):
        status_filter   = self.combo_status.currentText() if hasattr(self, 'combo_status') else None
        category_filter = self.combo_category.currentText() if hasattr(self, 'combo_category') else None
        priority_filter = self.combo_priority.currentText() if hasattr(self, 'combo_priority') else None
        search_text     = self.input_search.text().lower() if hasattr(self, 'input_search') else ""

        tasks = fetch_tasks(status_filter, category_filter, priority_filter)

        if search_text:
            tasks = [t for t in tasks if search_text in t["title"].lower()]

        self.table.setRowCount(len(tasks))
        for row, task in enumerate(tasks):
            def cell(text, align=Qt.AlignLeft | Qt.AlignVCenter):
                item = QTableWidgetItem(str(text) if text else "")
                item.setTextAlignment(align)
                return item

            self.table.setItem(row, 0, cell(task["id"], Qt.AlignCenter))
            self.table.setItem(row, 1, cell(task["title"]))
            self.table.setItem(row, 2, cell(task["category"]))

            pri_item = cell(task["priority"], Qt.AlignCenter)
            pri_color = PRIORITY_COLORS.get(task["priority"], "#e2e8f0")
            pri_item.setForeground(QColor(pri_color))
            self.table.setItem(row, 3, pri_item)

            due = task["due_date"] or ""
            if due:
                try:
                    from datetime import date
                    d = date.fromisoformat(due)
                    due = d.strftime("%d/%m/%Y")
                except Exception:
                    pass
            self.table.setItem(row, 4, cell(due, Qt.AlignCenter))

            # Status dengan warna
            sts_item = cell(task["status"], Qt.AlignCenter)
            sts_color = STATUS_COLORS.get(task["status"], "#e2e8f0")
            sts_item.setForeground(QColor(sts_color))
            self.table.setItem(row, 5, sts_item)

            created = task["created_at"] or ""
            self.table.setItem(row, 6, cell(created, Qt.AlignCenter))
            self.table.setItem(row, 7, cell(task["description"] or ""))

        stats = fetch_statistics()
        self.stat_total.setText(f"Total\n{stats['total']}")
        self.stat_selesai.setText(f"Selesai\n{stats['selesai']}")
        self.stat_berjalan.setText(f"Berjalan\n{stats['berjalan']}")
        self.stat_belum.setText(f"Belum Dikerjakan\n{stats['belum']}")

        self.statusBar().showMessage(
            f"Menampilkan {len(tasks)} dari {stats['total']} task  •  "
            f"Selesai: {stats['selesai']}  |  Berjalan: {stats['berjalan']}  |  Belum Dikerjakan: {stats['belum']}"
        )

    def _selected_task_id(self):
        selected = self.table.selectedItems()
        if not selected:
            return None
        row = self.table.currentRow()
        item = self.table.item(row, 0)
        if item:
            try:
                return int(item.text())
            except ValueError:
                return None
        return None
