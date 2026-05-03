import sys
import os

from PySide6.QtWidgets import QApplication
from PySide6.QtGui import QIcon

from db.database import init_db
from ui.ui_main import MainWindow


def load_stylesheet(app: QApplication, qss_path: str):
    if os.path.exists(qss_path):
        with open(qss_path, "r", encoding="utf-8") as f:
            app.setStyleSheet(f.read())
    else:
        print(f"[WARN] File style tidak ditemukan: {qss_path}")


def main():
    init_db()

    app = QApplication(sys.argv)
    app.setApplicationName("TaskFlow ")
    app.setOrganizationName("Mahasiswa Informatika")

    qss_path = os.path.join(os.path.dirname(__file__), "style.qss")
    load_stylesheet(app, qss_path)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
