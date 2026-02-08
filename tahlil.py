from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QPushButton,
    QHBoxLayout, QFrame
)
from PyQt5.QtGui import QPixmap, QPalette, QBrush, QFont
from PyQt5.QtCore import Qt

class TahlilSayfasi(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("e-Nabız - Tahlil Sonuçları")
        self.setGeometry(200, 100, 1200, 700)
        self.setMinimumSize(1000, 600)
        self.setAutoFillBackground(True)
        self.set_background("arka_plan3.jpg")

        self.init_ui()

    def resizeEvent(self, event):
        self.set_background("arka_plan3.jpg")

    def set_background(self, image_path):
        oImage = QPixmap(image_path)
        sImage = oImage.scaled(self.size(), Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)
        palette = QPalette()
        palette.setBrush(QPalette.Window, QBrush(sImage))
        self.setPalette(palette)

    def init_ui(self):
        self.ana_layout = QVBoxLayout(self)

        # Başlık
        self.baslik = QLabel()
        self.baslik.setFont(QFont("Segoe UI", 20, QFont.Bold))
        self.baslik.setStyleSheet("color: white; background-color: rgba(0,0,0,0.4); padding: 12px; border-radius: 10px;")
        self.baslik.setAlignment(Qt.AlignCenter)

        # Tarih butonları
        tarih_butonlari = QHBoxLayout()
        self.tarih_verileri = {
            "15 Kasım 2023": [
                "✔️ Kan Şekeri: 97 mg/dL (Normal)",
                "✔️ Hemoglobin: 14.2 g/dL (Normal)",
                "✔️ Kolesterol: 188 mg/dL (Normal)",
                "✔️ D Vitamini: 22 ng/mL (Düşük)",
                "✔️ Tansiyon: 118/75 mmHg (Normal)",
                "✔️ Karaciğer Enzimleri: ALT 18 U/L (Normal), AST 20 U/L (Normal)"
            ],
            "22 Haziran 2022": [
                "✔️ Kan Şekeri: 105 mg/dL (Yüksek)",
                "✔️ Hemoglobin: 13.5 g/dL (Normal)",
                "✔️ Kolesterol: 220 mg/dL (Yüksek)",
                "✔️ D Vitamini: 30 ng/mL (Normal)",
                "✔️ Tansiyon: 125/80 mmHg (Normal)",
                "✔️ Karaciğer Enzimleri: ALT 19 U/L (Normal), AST 18 U/L (Normal)"
            ],
            "10 Ocak 2020": [
                "✔️ Kan Şekeri: 88 mg/dL (Normal)",
                "✔️ Hemoglobin: 12.9 g/dL (Normal)",
                "✔️ Kolesterol: 195 mg/dL (Sınırda)",
                "✔️ D Vitamini: 26 ng/mL (Düşük)",
                "✔️ Tansiyon: 115/70 mmHg (Normal)",
                "✔️ Karaciğer Enzimleri: ALT 22 U/L (Normal), AST 20 U/L (Normal)"
            ],
            "3 Eylül 2025": [
                "✔️ Kan Şekeri: 92 mg/dL (Normal)",
                "✔️ Hemoglobin: 13.8 g/dL (Normal)",
                "✔️ Kolesterol: 198 mg/dL (Sınırda)",
                "✔️ D Vitamini: 24 ng/mL (Düşük)",
                "✔️ Tansiyon: 120/80 mmHg (Normal)",
                "✔️ Karaciğer Enzimleri: ALT 21 U/L (Normal), AST 19 U/L (Normal)"
            ]
        }

        for tarih in self.tarih_verileri.keys():
            btn = QPushButton(tarih)
            btn.setFixedSize(160, 40)
            btn.setStyleSheet("""
                QPushButton {
                    background-color: #ffffff;
                    color: #444;
                    font-weight: bold;
                    border-radius: 12px;
                }
                QPushButton:hover {
                    background-color: #e0e0e0;
                }
            """)
            btn.clicked.connect(lambda checked, t=tarih: self.guncelle_tahlil(t))
            tarih_butonlari.addWidget(btn)

        # Tahlil kutusu
        self.tahlil_kutusu = QFrame()
        self.tahlil_kutusu.setStyleSheet("background-color: rgba(255, 255, 255, 0.85); border-radius: 20px;")
        self.tahlil_layout = QVBoxLayout()
        self.tahlil_layout.setContentsMargins(20, 20, 20, 20)
        self.tahlil_layout.setSpacing(15)
        self.tahlil_kutusu.setLayout(self.tahlil_layout)

        # Layout'a yerleştirme
        self.ana_layout.addWidget(self.baslik)
        self.ana_layout.addLayout(tarih_butonlari)
        self.ana_layout.addSpacing(20)
        self.ana_layout.addWidget(self.tahlil_kutusu)
        self.ana_layout.addStretch()

        # Varsayılan yükleme
        self.guncelle_tahlil("3 Eylül 2025")

    def guncelle_tahlil(self, tarih):
        self.baslik.setText(f"🧪 {tarih} Sonuçları")

        # Önceki verileri temizle
        for i in reversed(range(self.tahlil_layout.count())):
            widget = self.tahlil_layout.itemAt(i).widget()
            if widget:
                widget.setParent(None)

        # Yeni verileri ekle
        for sonuc in self.tarih_verileri[tarih]:
            lbl = QLabel(sonuc)
            lbl.setFont(QFont("Segoe UI", 14))
            lbl.setStyleSheet("color: #333;")
            self.tahlil_layout.addWidget(lbl)
