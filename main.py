import sys
from PySide6.QtWidgets import QApplication
from backend import generer_csv_demo
from launcher import MainLauncher 

if __name__ == "__main__":
    generer_csv_demo()
    
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    
    launcher = MainLauncher()
    launcher.show()
    
    sys.exit(app.exec())