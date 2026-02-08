from PyQt5.QtWidgets import (
    QDialog, QVBoxLayout, QLabel, QPushButton, QLineEdit
)
from PyQt5.QtGui import QPixmap, QPalette, QBrush, QFont
from PyQt5.QtCore import Qt

class YardimPenceresi(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Yardım")
        self.setGeometry(300, 200, 520, 420)
        self.setAutoFillBackground(True)
        self.set_background("arka_plan2.jpg")
        self.init_ui()

    def set_background(self, image_path):
        oImage = QPixmap(image_path)
        sImage = oImage.scaled(self.size(), Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)
        palette = QPalette()
        palette.setBrush(QPalette.Window, QBrush(sImage))
        self.setPalette(palette)

    def resizeEvent(self, event):
        self.set_background("arka_plan2.jpg")

    def init_ui(self):
        self.layout = QVBoxLayout()

        baslik = QLabel("🆘 Sorun Nedir?")
        baslik.setFont(QFont("Segoe UI", 18, QFont.Bold))
        baslik.setStyleSheet("color: white; background-color: rgba(0,0,0,0.5); padding: 10px; border-radius: 10px;")
        baslik.setAlignment(Qt.AlignCenter)
        self.layout.addWidget(baslik)

        self.sorunlar = [
            "📅 Randevu alamıyorum",
            "🧪 Testlerim gözükmüyor",
            "💊 İlaçlarım gözükmüyor",
            "⏰ Randevu saatim yanlış"
        ]

        for text in self.sorunlar:
            lbl = QLabel(f"<a href='#'>{text}</a>")
            lbl.setFont(QFont("Segoe UI", 14))
            lbl.setStyleSheet("color: white; padding: 5px;")
            lbl.setTextFormat(Qt.RichText)
            lbl.setTextInteractionFlags(Qt.TextBrowserInteraction)
            lbl.setOpenExternalLinks(False)
            lbl.linkActivated.connect(self.goster_sorun_gideriliyor)
            self.layout.addWidget(lbl)

        self.diger_btn = QPushButton("🔍 Diğer")
        self.diger_btn.setFixedWidth(100)
        self.diger_btn.setStyleSheet("""
            QPushButton {
                background-color: #ffd54f;
                color: black;
                font-weight: bold;
                border-radius: 10px;
                padding: 5px;
            }
        """)
        self.diger_btn.clicked.connect(self.diger_aktif_et)
        self.layout.addWidget(self.diger_btn, alignment=Qt.AlignCenter)

        self.diger_yazi = QLabel("")
        self.diger_yazi.setFont(QFont("Segoe UI", 12))
        self.diger_yazi.setStyleSheet("color: white;")
        self.layout.addWidget(self.diger_yazi, alignment=Qt.AlignCenter)

        self.girdi_alani = QLineEdit()
        self.girdi_alani.setPlaceholderText("Sorununuzu buraya yazınız...")
        self.girdi_alani.setVisible(False)
        self.layout.addWidget(self.girdi_alani, alignment=Qt.AlignCenter)

        self.ok_btn = QPushButton("✔️")
        self.ok_btn.setFixedWidth(50)
        self.ok_btn.setVisible(False)
        self.ok_btn.clicked.connect(self.goster_sorun_gideriliyor)
        self.layout.addWidget(self.ok_btn, alignment=Qt.AlignCenter)

        self.sonuc_label = QLabel("")
        self.sonuc_label.setFont(QFont("Segoe UI", 12, QFont.Bold))
        self.sonuc_label.setStyleSheet("color: #00ff99;")
        self.sonuc_label.setAlignment(Qt.AlignCenter)
        self.layout.addWidget(self.sonuc_label)

        email = QLabel("📧 destek@enabizapp.com")
        email.setFont(QFont("Segoe UI", 10, QFont.StyleItalic))
        email.setStyleSheet("color: #ffee58;")
        self.layout.addWidget(email, alignment=Qt.AlignRight)

        self.setLayout(self.layout)

    def goster_sorun_gideriliyor(self):
        self.sonuc_label.setText("✅ Sorununuz gideriliyor...")

    def diger_aktif_et(self):
        self.diger_yazi.setText("✍️ Sorununuzu buraya yazınız:")
        self.girdi_alani.setVisible(True)
        self.ok_btn.setVisible(True)
        self.sonuc_label.setText("")
