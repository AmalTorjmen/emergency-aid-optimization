import sys
from PySide6.QtWidgets import (QWidget, QVBoxLayout, QPushButton, QLabel, 
                               QHBoxLayout, QFrame)
from PySide6.QtCore import Qt
from frontend import ModernLogisticsApp

class MainLauncher(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Operations Decision Suite")
        self.setFixedSize(450, 650)
        self.setWindowFlags(Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground)
        
        self.setStyleSheet("""
            QFrame#MainContainer {
                background-color: #121218;
                border: 1px solid #2a2a35;
                border-radius: 12px;
            }
            QLabel#HeaderTitle {
                color: #ffffff;
                font-size: 18px;
                font-weight: 700;
                letter-spacing: 1px;
                margin-top: 15px;
            }
            QLabel#HeaderSub {
                color: #878a99;
                font-size: 11px;
                text-transform: uppercase;
                margin-bottom: 20px;
            }
            QPushButton {
                background-color: #1e1e24;
                color: #ffffff;
                border: 1px solid #2a2a35;
                border-radius: 8px;
                padding: 15px;
                text-align: left;
                margin-bottom: 8px;
            }
            QPushButton:hover {
                background-color: #26262e;
                border-color: #5c7cfa;
            }
            /* Style pour le texte à l'intérieur du bouton */
            .btn-title { font-weight: bold; font-size: 13px; color: #5c7cfa; }
            .btn-desc { font-size: 11px; color: #878a99; }
        """)
        self.init_ui()

    def create_module_button(self, title, description, callback=None):
        btn = QPushButton()
        layout = QVBoxLayout(btn)
        layout.setSpacing(2)
        
        lbl_title = QLabel(title)
        lbl_title.setStyleSheet("font-weight: bold; font-size: 13px; color: #5c7cfa; background: transparent; border:none;")
        
        lbl_desc = QLabel(description)
        lbl_desc.setStyleSheet("font-size: 11px; color: #878a99; background: transparent; border:none;")
        lbl_desc.setWordWrap(True)
        
        layout.addWidget(lbl_title)
        layout.addWidget(lbl_desc)
        
        if callback:
            btn.clicked.connect(callback)
        return btn

    def init_ui(self):
        main_layout = QVBoxLayout(self)
        container = QFrame()
        container.setObjectName("MainContainer")
        layout = QVBoxLayout(container)
        layout.setContentsMargins(25, 20, 25, 25)

        # Header
        close_btn = QPushButton("✕")
        close_btn.setFixedSize(30, 30)
        close_btn.setStyleSheet("background:transparent; border:none; color:#555; font-size:16px;")
        close_btn.clicked.connect(self.close)
        layout.addWidget(close_btn, 0, Qt.AlignRight)

        title = QLabel("OPTIMIZATION SUITE")
        title.setObjectName("HeaderTitle")
        layout.addWidget(title, 0, Qt.AlignCenter)
        
        subtitle = QLabel("Sélectionnez un moteur de résolution")
        subtitle.setObjectName("HeaderSub")
        layout.addWidget(subtitle, 0, Qt.AlignCenter)

        # Boutons de modules
        # 1. HUMANITAIRE (Lié à votre frontend.py actuel)
        btn_human = self.create_module_button(
            "HUMANITAIRE", 
            "Acheminement de l'aide alimentaire aux zones sinistrées",
            self.launch_optimizer
        )
        # Accentuer le bouton actif
        btn_human.setStyleSheet("background-color: #1e1e24; border: 1px solid #5c7cfa; border-radius: 8px;")
        
        layout.addWidget(btn_human)

        # Autres boutons (Placeholders)
        layout.addWidget(self.create_module_button("TRANSPORT", "Affectation des aéronefs et gestion du surclassement passagers"))
        layout.addWidget(self.create_module_button("TÉLÉCOMS", "Allocation de fréquences radio sans interférence par cellule"))
        layout.addWidget(self.create_module_button("SERVICES PUBLICS", "Optimisation de l'implantation des stations de recharge électrique"))
        layout.addWidget(self.create_module_button("RH / PLANNING", "Planification minimale du personnel par quart de travail"))

        layout.addStretch()
        main_layout.addWidget(container)

    def launch_optimizer(self):
        self.main_app = ModernLogisticsApp()
        self.main_app.show()
        self.hide()