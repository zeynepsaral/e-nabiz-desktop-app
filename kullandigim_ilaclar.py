from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout, QHBoxLayout, QFrame
from PyQt5.QtGui import QPixmap, QPalette, QBrush, QFont
from PyQt5.QtCore import Qt


class IlaclarSayfasi(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Kullandığım İlaçlar")
        self.setGeometry(200, 100, 1200, 700)
        self.setMinimumSize(1000, 600)
        self.setAutoFillBackground(True)
        self.set_background("arka_plan6.jpg")
        self.init_ui()

    def resizeEvent(self, event):
        self.set_background("arka_plan6.jpg")

    def set_background(self, image_path):
        oImage = QPixmap(image_path)
        sImage = oImage.scaled(self.size(), Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)
        palette = QPalette()
        palette.setBrush(QPalette.Window, QBrush(sImage))
        self.setPalette(palette)

    def init_ui(self):
        ana_layout = QVBoxLayout(self)
        ana_layout.setContentsMargins(40, 40, 40, 40)
        ana_layout.setSpacing(20)

        # Başlık
        baslik_kutu = QFrame()
        baslik_kutu.setFixedSize(600, 60)
        baslik_kutu.setStyleSheet("background-color: rgba(0,0,0,0.6); border-radius: 15px;")

        etiket = QLabel("💊 Kullandığım İlaçlar")
        etiket.setFont(QFont("Segoe UI", 20, QFont.Bold))
        etiket.setStyleSheet("color: white;")
        etiket.setAlignment(Qt.AlignCenter)

        kutu_layout = QVBoxLayout(baslik_kutu)
        kutu_layout.setContentsMargins(0, 0, 0, 0)
        kutu_layout.addWidget(etiket)

        ana_layout.addWidget(baslik_kutu, alignment=Qt.AlignCenter)

        # İlaç Bilgileri
        ilac_listesi = [
            {"ad": "Parol", "doz": "500 mg", "saat": "Sabah 08:00 - Akşam 20:00"},
            {"ad": "Augmentin", "doz": "1000 mg", "saat": "Sabah 09:00 - Gece 21:00"},
            {"ad": "Ventolin Sprey", "doz": "2 puf", "saat": "Günde 3 kez"},
            {"ad": "Nexium", "doz": "40 mg", "saat": "Kahvaltıdan önce"},
            {"ad": "B12 Vitamini", "doz": "1 ampul", "saat": "Haftada 1 kez"}
        ]

        for ilac in ilac_listesi:
            ilac_kutusu = QFrame()
            ilac_kutusu.setStyleSheet("background-color: rgba(255, 255, 255, 0.85); border-radius: 15px;")
            ilac_kutusu.setFixedHeight(90)

            ilac_layout = QVBoxLayout(ilac_kutusu)
            ilac_layout.setContentsMargins(20, 10, 20, 10)

            ad_label = QLabel(f"🧪 İlaç: {ilac['ad']}")
            ad_label.setFont(QFont("Segoe UI", 13, QFont.Bold))
            doz_label = QLabel(f"💉 Doz: {ilac['doz']} | ⏰ Saat: {ilac['saat']}")
            doz_label.setFont(QFont("Segoe UI", 12))

            ilac_layout.addWidget(ad_label)
            ilac_layout.addWidget(doz_label)

            ana_layout.addWidget(ilac_kutusu)

