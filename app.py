# app.py
import sys
sys.path.append(".")
from PySide6.QtWidgets import QApplication
from PySide6.QtGui import QIcon, QFont
from ui.main_window import MainWindow

def load_stylesheet(path: str) -> str:
    try:
        with open(path, "r") as f:
            return f.read()
    except Exception as e:
        print(f"Failed to load stylesheet: {e}")
        return ""

def main():
    app = QApplication(sys.argv)

    # Set a default font to avoid QFont warnings
    default_font = QFont("Segoe UI", 10)  # you can change font/size
    app.setFont(default_font)

    # Load Dark Theme
    dark_qss = load_stylesheet("assets/themes/dark.qss")
    if dark_qss:
        app.setStyleSheet(dark_qss)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())

if __name__ == "__main__":
    main()
