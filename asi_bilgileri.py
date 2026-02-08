from PyQt5.QtWidgets import (
    QWidget, QLabel, QVBoxLayout, QHBoxLayout, QFrame, QListWidget
)
from PyQt5.QtGui import QPixmap, QPalette, QBrush, QFont
from PyQt5.QtCore import Qt

class AsiBilgileri(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Aşı Bilgilerim")
        self.setGeometry(200, 100, 1200, 700)
        self.setMinimumSize(1000, 600)
        self.setAutoFillBackground(True)
        self.set_background("arka_plan4.jpg")
        self.init_ui()

    def resizeEvent(self, event):
        self.set_background("arka_plan4.jpg")

    def set_background(self, image_path):
        oImage = QPixmap(image_path)
        sImage = oImage.scaled(self.size(), Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)
        palette = QPalette()
        palette.setBrush(QPalette.Window, QBrush(sImage))
        self.setPalette(palette)

    def init_ui(self):
        ana_layout = QHBoxLayout(self)
        ana_layout.setContentsMargins(30, 30, 30, 30)
        ana_layout.setSpacing(20)

        # Panel oluşturucu
        def create_panel(content_widget):
            panel = QFrame()
            panel.setFixedSize(320, 330)
            panel.setStyleSheet("""
                background-color: rgba(255, 255, 255, 0.78);
                border-radius: 18px;
            """)
            layout = QVBoxLayout(panel)
            layout.setContentsMargins(20, 20, 20, 20)
            layout.setSpacing(10)
            layout.addWidget(content_widget)
            return panel

        # Yapılan Aşılar
        yapilan_asilar = QListWidget()
        yapilan_asilar.addItems([
            "COVID-19 - 15.01.2023",
            "Grip Aşısı - 12.11.2022",
            "Tetanos - 25.07.2020",
            "Hepatit B - 03.03.2019",
            "HPV Aşısı - 20.04.2021",
            "Kuduz Aşısı - 01.08.2018"
        ])
        yapilan_asilar.setStyleSheet("font-size: 13px; padding: 5px;")
        baslik_sol = QLabel("💉 Yapılan Aşılar")
        baslik_sol.setAlignment(Qt.AlignCenter)
        baslik_sol.setFont(QFont("Segoe UI", 14, QFont.Bold))
        baslik_sol.setStyleSheet("color: #2F4F4F;")
        sol_panel = create_panel(self._wrap_with_title(baslik_sol, yapilan_asilar))

        # Orta panel: Başlık + metin ORTALI
        metin = QLabel("""
📚 Aşıların Önemi
Aşılar bağışıklık sistemimizi güçlendirir ve hastalıkları önlemeye yardımcı olur.
Toplum bağışıklığı sayesinde salgınlar önlenebilir.
Düzenli aşılar, kişisel ve toplumsal sağlığın korunmasında hayati rol oynar.
        """)
        metin.setFont(QFont("Segoe UI", 12))
        metin.setStyleSheet("color: #333;")
        metin.setAlignment(Qt.AlignCenter)
        metin.setWordWrap(True)
        orta_panel = create_panel(metin)

        # Yaklaşan Aşılar
        yaklasan_asilar = QListWidget()
        yaklasan_asilar.addItems([
            "Grip Aşısı (Yıllık) - Kasım 2025",
            "Tetanos (10 yılda bir) - Temmuz 2030",
            "COVID-19 (Hatırlatma) - Eylül 2025",
            "HPV Hatırlatma - Aralık 2026",
            "Hepatit A - Haziran 2026"
        ])
        yaklasan_asilar.setStyleSheet("font-size: 13px; padding: 5px;")
        baslik_sag = QLabel("📅 Yaklaşan Aşılar")
        baslik_sag.setAlignment(Qt.AlignCenter)
        baslik_sag.setFont(QFont("Segoe UI", 14, QFont.Bold))
        baslik_sag.setStyleSheet("color: #2F4F4F;")
        sag_panel = create_panel(self._wrap_with_title(baslik_sag, yaklasan_asilar))

        # Ekle
        ana_layout.addWidget(sol_panel)
        ana_layout.addWidget(orta_panel)
        ana_layout.addWidget(sag_panel)

    def _wrap_with_title(self, title_label, content_widget):
        wrapper = QVBoxLayout()
        wrapper.setSpacing(12)
        wrapper.addWidget(title_label)
        wrapper.addWidget(content_widget)
        container = QWidget()
        container.setLayout(wrapper)
        return container
