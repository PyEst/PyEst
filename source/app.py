import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PyQt6.QtWidgets import QApplication
from core.viewmodel import StatisticViewModel
from ui.main_window import MainWindow

def main():
    app=QApplication(sys.argv); app.setStyle("Fusion"); vm=StatisticViewModel(); w=MainWindow(vm); w.show(); return app.exec()

if __name__=="__main__":
    raise SystemExit(main())
