from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QGridLayout, QFrame
from PyQt5.QtGui import QPixmap, QPalette, QBrush, QFont
from PyQt5.QtCore import Qt

class RontgenSayfasi(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Röntgen Görüntüleri")
        self.setGeometry(200, 100, 1200, 700)
        self.setMinimumSize(1000, 600)
        self.setAutoFillBackground(True)
        self.set_background("arka_plan8.jpg")
        self.init_ui()

    def resizeEvent(self, event):
        self.set_background("arka_plan8.jpg")

    def set_background(self, image_path):
        oImage = QPixmap(image_path)
        sImage = oImage.scaled(self.size(), Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)
        palette = QPalette()
        palette.setBrush(QPalette.Window, QBrush(sImage))
        self.setPalette(palette)

    def init_ui(self):
        ana_layout = QVBoxLayout(self)
        ana_layout.setContentsMargins(30, 30, 30, 30)
        ana_layout.setSpacing(20)

        baslik = QLabel("🩻 Röntgen Görüntülerim")
        baslik.setFont(QFont("Segoe UI", 20, QFont.Bold))
        baslik.setAlignment(Qt.AlignCenter)
        baslik.setStyleSheet("color: white; background-color: rgba(0,0,0,0.5); padding: 12px; border-radius: 10px;")
        ana_layout.addWidget(baslik)

        grid = QGridLayout()
        grid.setSpacing(25)

        rontgenler = [
            ("r1.jpg", "12.03.2024"),
            ("r2.jpg", "27.06.2023"),
            ("r3.jpg", "14.01.2023"),
            ("r4.jpg", "05.10.2022")
        ]

        for i, (resim, tarih) in enumerate(rontgenler):
            kart = QFrame()
            kart.setStyleSheet("background-color: rgba(255, 255, 255, 0.87); border-radius: 12px;")
            kart_layout = QVBoxLayout(kart)
            kart_layout.setContentsMargins(10, 10, 10, 10)
            kart_layout.setSpacing(10)

            img_label = QLabel()
            pixmap = QPixmap(resim).scaled(260, 160, Qt.KeepAspectRatio, Qt.SmoothTransformation)
            img_label.setPixmap(pixmap)
            img_label.setAlignment(Qt.AlignCenter)

            tarih_label = QLabel(f"📅 {tarih}")
            tarih_label.setFont(QFont("Segoe UI", 11, QFont.Bold))
            tarih_label.setAlignment(Qt.AlignCenter)
            tarih_label.setStyleSheet("color: #333;")

            kart_layout.addWidget(img_label)
            kart_layout.addWidget(tarih_label)

            grid.addWidget(kart, i // 2, i % 2)

        ana_layout.addLayout(grid)
