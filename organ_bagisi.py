from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QListWidget, QListWidgetItem,
    QMessageBox, QDialog, QFormLayout, QLineEdit, QPushButton
)
from PyQt5.QtGui import QPixmap, QPalette, QBrush, QFont
from PyQt5.QtCore import Qt


class OnayFormu(QDialog):
    def __init__(self, hasta_bilgisi):
        super().__init__()
        self.setWindowTitle("Organ Bağışı Onayı")
        self.setGeometry(400, 250, 400, 250)
        self.setStyleSheet("background-color: #f0f0f0;")

        layout = QFormLayout()
        layout.addRow("Seçilen Hasta:", QLabel(hasta_bilgisi))

        self.ad = QLineEdit()
        self.tc = QLineEdit()
        self.tel = QLineEdit()

        layout.addRow("Adınız Soyadınız:", self.ad)
        layout.addRow("T.C. Kimlik No:", self.tc)
        layout.addRow("Telefon Numaranız:", self.tel)

        onay_btn = QPushButton("✅ Onayla")
        onay_btn.clicked.connect(self.onayla)
        layout.addWidget(onay_btn)

        self.setLayout(layout)

    def onayla(self):
        if self.ad.text() and self.tc.text() and self.tel.text():
            QMessageBox.information(self, "Teşekkürler", "Organ bağışı formunuz alındı. İlgili birim sizinle iletişime geçecektir.")
            self.accept()
        else:
            QMessageBox.warning(self, "Eksik Bilgi", "Lütfen tüm alanları doldurunuz.")


class OrganBagisiSayfasi(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Organ Bağışı Listesi")
        self.setGeometry(200, 100, 1000, 600)
        self.setMinimumSize(900, 500)
        self.setAutoFillBackground(True)
        self.set_background("arka_plan11.jpg")

        self.init_ui()

    def resizeEvent(self, event):
        self.set_background("arka_plan11.jpg")

    def set_background(self, image_path):
        bg = QPixmap(image_path)
        scaled_bg = bg.scaled(self.size(), Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)
        palette = QPalette()
        palette.setBrush(QPalette.Window, QBrush(scaled_bg))
        self.setPalette(palette)

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(20)

        baslik = QLabel("🫀 Organ Nakli Bekleyen Hastalar")
        baslik.setFont(QFont("Segoe UI", 20, QFont.Bold))
        baslik.setStyleSheet("color: white; background-color: rgba(0,0,0,0.5); padding: 14px; border-radius: 12px;")
        baslik.setAlignment(Qt.AlignCenter)

        self.liste = QListWidget()
        self.liste.setStyleSheet("""
            QListWidget {
                background-color: rgba(255, 255, 255, 0.85);
                border-radius: 12px;
                font-size: 14px;
            }
            QListWidget::item {
                padding: 10px;
            }
            QListWidget::item:hover {
                background-color: #dcedc8;
            }
        """)

        hastalar = [
            "Adana, Şehir Hastanesi - Ayşe K. (35) - Böbrek",
            "İstanbul, Cerrahpaşa - Mehmet A. (42) - Kalp",
            "Ankara, Hacettepe - Elif B. (29) - Karaciğer",
            "İzmir, Ege Üniv. - Yusuf T. (50) - Akciğer",
            "Gaziantep, Devlet Hst. - Hatice N. (44) - Böbrek",
            "Bursa, Uludağ Üniv. - Kenan M. (38) - Pankreas",
            "Trabzon, Ahi Evren - Gülcan D. (27) - Kalp",
            "Van, Bölge Hst. - Ali Ş. (33) - Karaciğer",
            "Samsun, Eğitim Arş. - Ece Z. (48) - Akciğer",
            "Konya, Meram Tıp - Selim K. (60) - Kalp",
            "Mersin, Toros Devlet - Derya T. (25) - Böbrek",
            "Kocaeli, SEKA - Nihat B. (46) - Karaciğer"
        ]

        for hasta in hastalar:
            item = QListWidgetItem(hasta)
            self.liste.addItem(item)

        self.liste.itemClicked.connect(self.hasta_secildi)

        layout.addWidget(baslik)
        layout.addWidget(self.liste)

    def hasta_secildi(self, item):
        form = OnayFormu(item.text())
        form.exec_()
