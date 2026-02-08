from PyQt5.QtWidgets import (
    QWidget, QLabel, QListWidget, QVBoxLayout, QHBoxLayout, QFrame
)
from PyQt5.QtGui import QPixmap, QPalette, QBrush, QFont
from PyQt5.QtCore import Qt


class AlerjiBilgileri(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Alerji Bilgilerim")
        self.setGeometry(200, 100, 1200, 700)
        self.setMinimumSize(1000, 600)
        self.setAutoFillBackground(True)
        self.set_background("arka_plan5.jpg")

        self.init_ui()

    def resizeEvent(self, event):
        self.set_background("arka_plan5.jpg")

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

        # 🔒 Sabit genişlikte başlık alanı
        baslik_cerceve = QFrame()
        baslik_cerceve.setFixedSize(600, 60)
        baslik_cerceve.setStyleSheet("background-color: rgba(0, 0, 0, 0.5); border-radius: 15px;")

        etiket = QLabel("🌿 Alerji Bilgilerim")
        etiket.setFont(QFont("Segoe UI", 20, QFont.Bold))
        etiket.setStyleSheet("color: white;")
        etiket.setAlignment(Qt.AlignCenter)

        cerceve_layout = QVBoxLayout(baslik_cerceve)
        cerceve_layout.setContentsMargins(0, 0, 0, 0)
        cerceve_layout.addWidget(etiket)

        ana_layout.addWidget(baslik_cerceve, alignment=Qt.AlignCenter)

        # İçerik bölgesi: 2 panel (sol - sağ)
        alt_bolum = QHBoxLayout()
        alt_bolum.setSpacing(25)

        # Sol panel: Alerji listesi
        alerji_listesi = QListWidget()
        alerji_listesi.addItems([
            "Polen Alerjisi",
            "Toz Alerjisi",
            "Laktoz İntoleransı",
            "Fıstık Alerjisi",
            "Deniz Ürünleri Alerjisi",
            "Hayvan Tüyü Alerjisi",
            "İlaç Alerjisi (Penisilin)",
            "Yumurta Alerjisi"
        ])
        alerji_listesi.setStyleSheet("font-size: 14px; padding: 6px;")

        sol_kutu = QFrame()
        sol_kutu.setFixedSize(400, 350)
        sol_kutu.setStyleSheet("background-color: rgba(255,255,255,0.85); border-radius: 16px;")
        sol_layout = QVBoxLayout(sol_kutu)
        sol_baslik = QLabel("🔬 Tespit Edilen Alerjiler")
        sol_baslik.setFont(QFont("Segoe UI", 14, QFont.Bold))
        sol_baslik.setAlignment(Qt.AlignCenter)
        sol_layout.addWidget(sol_baslik)
        sol_layout.addWidget(alerji_listesi)

        # Sağ panel: Açıklayıcı bilgi
        bilgi_yazi = QLabel("""
📄 Alerji Açıklamaları

Alerjiler, bağışıklık sistemimizin bazı maddelere karşı gösterdiği aşırı tepkilerdir.
En sık görülen belirtiler: kaşıntı, döküntü, hapşırık, göz yaşarması ve nefes darlığıdır.
Alerji tedavisinde hekiminizin önerdiği testler ve korunma yolları önemlidir.

Besin, mevsimsel veya çevresel alerjiler en yaygın türlerdendir.
        """)
        bilgi_yazi.setFont(QFont("Segoe UI", 12))
        bilgi_yazi.setStyleSheet("color: #333;")
        bilgi_yazi.setWordWrap(True)

        sag_kutu = QFrame()
        sag_kutu.setFixedSize(600, 350)
        sag_kutu.setStyleSheet("background-color: rgba(255,255,255,0.85); border-radius: 16px;")
        sag_layout = QVBoxLayout(sag_kutu)
        sag_layout.addWidget(bilgi_yazi)

        # Layout'a ekle
        alt_bolum.addWidget(sol_kutu)
        alt_bolum.addWidget(sag_kutu)
        ana_layout.addLayout(alt_bolum)
