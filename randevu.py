import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QVBoxLayout, QHBoxLayout,
    QLineEdit, QPushButton, QFrame, QScrollArea, QMessageBox
)
from PyQt5.QtGui import QFont, QPixmap, QPalette, QBrush
from PyQt5.QtCore import Qt

class RandevuSayfasi(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("🗓️ Randevu Sistemi")
        self.setGeometry(200, 100, 1200, 700)
        self.setMinimumSize(1000, 600)
        self.setAutoFillBackground(True)
        self.set_background("arka_plan7.jpg")

        self.init_ui()

    def resizeEvent(self, event):
        self.set_background("arka_plan7.jpg")

    def set_background(self, image_path):
        bg = QPixmap(image_path)
        scaled = bg.scaled(self.size(), Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)
        palette = QPalette()
        palette.setBrush(QPalette.Window, QBrush(scaled))
        self.setPalette(palette)

    def init_ui(self):
        self.layout = QVBoxLayout(self)
        self.giris_ekrani()

    def giris_ekrani(self):
        self.clear_layout(self.layout)

        form = QVBoxLayout()

        self.inputs = []
        for label in ["Şehir", "Hastane", "Tarih (GG.AA.YYYY)", "Saat", "Bölüm"]:
            inp = QLineEdit()
            inp.setPlaceholderText(label)
            inp.setFixedHeight(40)
            inp.setFont(QFont("Segoe UI", 11))
            self.inputs.append(inp)
            form.addWidget(inp)

        btn = QPushButton("➡️ Devam Et")
        btn.setStyleSheet("padding: 10px; font-size: 14px; font-weight: bold; border-radius: 10px;")
        btn.clicked.connect(self.doktor_ekrani)
        form.addWidget(btn, alignment=Qt.AlignRight)

        container = QFrame()
        container.setStyleSheet("background-color: rgba(255,255,255,0.9); border-radius: 18px;")
        container.setLayout(form)
        container.setFixedWidth(420)
        container.setContentsMargins(20, 20, 20, 20)

        self.layout.addStretch()
        self.layout.addWidget(container, alignment=Qt.AlignCenter)
        self.layout.addStretch()

    def doktor_ekrani(self):
        self.clear_layout(self.layout)

        doktorlar = [
            ("Dr. Ayşe Yılmaz", "Prof. Dr.", "İstanbul Üniversitesi", "🌟 Çok ilgili ve başarılı."),
            ("Dr. Mehmet Demir", "Doç. Dr.", "Ankara Tıp Fakültesi", "😐 İlgisi yetersizdi."),
            ("Dr. Elif Koç", "Uzm. Dr.", "Hacettepe Üniversitesi", "✅ Çok memnun kaldım."),
            ("Dr. Baran Kaya", "Dr.", "Ege Üniversitesi", "⏳ Bekleme süresi uzundu."),
            ("Dr. Duygu Acar", "Uzm. Dr.", "Çukurova Üniversitesi", "🤝 Kibar ve açıklayıcıydı."),
            ("Dr. Yunus Saral", "Prof. Dr.", "Atatürk Üniversitesi", "🏆 Dünyadaki en mükemmel doktor.")
        ]

        grid_layout = QVBoxLayout()
        for i in range(0, len(doktorlar), 3):
            row = QHBoxLayout()
            for doc in doktorlar[i:i+3]:
                row.addWidget(self.doktor_karti(*doc))
            grid_layout.addLayout(row)

        scroll = QScrollArea()
        scroll_widget = QWidget()
        scroll_widget.setLayout(grid_layout)
        scroll.setWidget(scroll_widget)
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("background: transparent;")

        self.layout.addWidget(scroll)

    def doktor_karti(self, isim, unvan, uni, yorum):
        frame = QFrame()
        frame.setStyleSheet("background-color: rgba(255,255,255,0.93); border-radius: 16px;")
        frame.setFixedSize(340, 210)

        layout = QVBoxLayout(frame)
        layout.setContentsMargins(15, 15, 15, 15)

        baslik = QLabel(f"{isim} - {unvan}")
        baslik.setFont(QFont("Segoe UI", 12, QFont.Bold))
        detay = QLabel(f"🎓 {uni}\n💬 {yorum}")
        detay.setFont(QFont("Segoe UI", 10))
        detay.setWordWrap(True)

        buton = QPushButton("📅 Randevu Al")
        buton.setStyleSheet("""
            QPushButton {
                background-color: #c8e6c9;
                padding: 8px;
                font-weight: bold;
                border-radius: 8px;
            }
            QPushButton:hover {
                background-color: #a5d6a7;
            }
        """)
        buton.clicked.connect(lambda: self.randevu_al(isim))

        layout.addWidget(baslik)
        layout.addWidget(detay)
        layout.addStretch()
        layout.addWidget(buton)

        return frame

    def randevu_al(self, doktor_adi):
        msg = QMessageBox(self)
        msg.setWindowTitle("Randevu Alındı")
        msg.setText(f"✅ {doktor_adi} için randevunuz başarıyla alınmıştır!")
        msg.setStyleSheet("QLabel { font-size: 14px; } QPushButton { padding: 6px 16px; }")
        msg.exec_()

    def clear_layout(self, layout):
        while layout.count():
            item = layout.takeAt(0)
            widget = item.widget()
            if widget:
                widget.setParent(None)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    pencere = RandevuSayfasi()
    pencere.show()
    sys.exit(app.exec_())
