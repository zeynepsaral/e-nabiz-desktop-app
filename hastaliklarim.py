from PyQt5.QtWidgets import (
    QWidget, QLabel, QVBoxLayout, QHBoxLayout, QFrame
)
from PyQt5.QtGui import QPixmap, QPalette, QBrush, QFont
from PyQt5.QtCore import Qt


class Hastaliklarim(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Hastalıklarım")
        self.setGeometry(200, 100, 1200, 700)
        self.setMinimumSize(1000, 600)
        self.setAutoFillBackground(True)
        self.set_background("arka_plan9.jpg")

        self.init_ui()

    def resizeEvent(self, event):
        self.set_background("arka_plan9.jpg")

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

        baslik = QLabel("🧬 Hastalıklarım")
        baslik.setFont(QFont("Segoe UI", 20, QFont.Bold))
        baslik.setAlignment(Qt.AlignCenter)
        baslik.setStyleSheet("color: white; background-color: rgba(0,0,0,0.5); padding: 14px; border-radius: 12px;")
        ana_layout.addWidget(baslik)

        hastaliklar = [
            ("Şeker Hastalığı", "Dr. Ayşe Demir"),
            ("Tansiyon Problemi", "Dr. Mehmet Yılmaz"),
            ("Sivilce Sorunları", "Dr. Elif Karaca"),
            ("Eklem Ağrıları", "Dr. Burak Aydın"),
            ("Migren", "Dr. Deniz Aksoy"),
            ("Mevsimsel Alerji", "Dr. Canan Erdem")
        ]

        for i in range(0, len(hastaliklar), 3):
            satir_layout = QHBoxLayout()
            satir_layout.setSpacing(25)

            for j in range(3):
                if i + j >= len(hastaliklar):
                    break
                isim, doktor = hastaliklar[i + j]

                kart = QFrame()
                kart.setFixedSize(260, 160)
                kart.setStyleSheet("background-color: rgba(255,255,255,0.85); border-radius: 15px;")
                kart_layout = QVBoxLayout(kart)
                kart_layout.setContentsMargins(15, 15, 15, 15)

                hastalik_label = QLabel(f"🦠 {isim}")
                hastalik_label.setFont(QFont("Segoe UI", 13, QFont.Bold))
                hastalik_label.setStyleSheet("color: #333;")
                hastalik_label.setAlignment(Qt.AlignCenter)

                doktor_label = QLabel(f"👨‍⚕️ Teşhis: {doktor}")
                doktor_label.setFont(QFont("Segoe UI", 11))
                doktor_label.setStyleSheet("color: #555;")
                doktor_label.setAlignment(Qt.AlignCenter)

                kart_layout.addWidget(hastalik_label)
                kart_layout.addSpacing(10)
                kart_layout.addWidget(doktor_label)

                satir_layout.addWidget(kart)

            ana_layout.addLayout(satir_layout)
