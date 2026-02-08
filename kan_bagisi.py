from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout, QHBoxLayout, QFrame, QListWidget, QListWidgetItem, QApplication
from PyQt5.QtGui import QPixmap, QPalette, QBrush, QFont, QColor
from PyQt5.QtCore import Qt, QTimer

class KanBagisiSayfasi(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Kan Bağışı Bilgilendirme")
        self.setGeometry(200, 100, 1200, 700)
        self.setMinimumSize(1000, 600)
        self.setAutoFillBackground(True)
        self.set_background("arka_plan10.jpg")

        self.init_ui()

    def resizeEvent(self, event):
        self.set_background("arka_plan10.jpg")

    def set_background(self, image_path):
        oImage = QPixmap(image_path)
        sImage = oImage.scaled(self.size(), Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)
        palette = QPalette()
        palette.setBrush(QPalette.Window, QBrush(sImage))
        self.setPalette(palette)

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(25)

        # Başlık
        baslik = QLabel("🩸 Kan Verilmesini Engelleyen Durumlar")
        baslik.setFont(QFont("Segoe UI", 18, QFont.Bold))
        baslik.setStyleSheet("color: white; background-color: rgba(0,0,0,0.6); padding: 12px; border-radius: 10px;")
        baslik.setAlignment(Qt.AlignCenter)
        layout.addWidget(baslik)

        # Engelleyici durumlar listesi
        durumlar = QListWidget()
        durumlar.setStyleSheet("background-color: rgba(255,255,255,0.8); font-size: 14px;")
        durumlar.addItems([
            "✔️ 1 yıl içinde piercing veya dövme yaptırmak",
            "✔️ Kronik hastalık sahibi olmak (kontrolsüz diyabet, tansiyon)",
            "✔️ Kanser tedavisi görmüş olmak",
            "✔️ Son 1 ay içinde antibiyotik kullanmak",
            "✔️ Hamile olmak veya yeni doğum yapmış olmak",
            "✔️ Aktif enfeksiyon (ateş, boğaz ağrısı vb.) geçirmek",
            "✔️ Cinsel yolla bulaşan hastalıklar taşımak",
            "✔️ Alerji krizinde olmak"
        ])
        layout.addWidget(durumlar)

        # İhtiyaç listesi başlığı
        kan_baslik = QLabel("🏥 Hastanelerin Kan Grubu İhtiyaçları")
        kan_baslik.setFont(QFont("Segoe UI", 16, QFont.Bold))
        kan_baslik.setStyleSheet("color: white; background-color: rgba(0,0,0,0.6); padding: 10px; border-radius: 10px;")
        kan_baslik.setAlignment(Qt.AlignCenter)
        layout.addWidget(kan_baslik)

        # Kan ihtiyacı kutusu
        self.kan_listesi = QListWidget()
        self.kan_listesi.setStyleSheet("background-color: rgba(255,255,255,0.8); font-size: 14px;")
        self.acil_item = QListWidgetItem("‼️ Ankara Şehir Hastanesi - 0 Rh- (ÇOK ACİL)")
        self.acil_item.setBackground(QColor("#ff5252"))
        self.acil_item.setForeground(QColor("white"))
        self.kan_listesi.addItem(self.acil_item)

        diger = [
            "İstanbul Cerrahpaşa - A Rh+",
            "İzmir Ege Üniv. - AB Rh-",
            "Samsun Devlet Hastanesi - B Rh+",
            "Gaziantep Eğitim Araştırma - 0 Rh+",
            "Konya Meram - A Rh-"
        ]
        for d in diger:
            self.kan_listesi.addItem(QListWidgetItem(d))

        layout.addWidget(self.kan_listesi)

        # Yanıp sönme efekti başlat
        self.kirmizi = True
        self.timer = QTimer()
        self.timer.timeout.connect(self.yanip_son)
        self.timer.start(500)

    def yanip_son(self):
        if self.kirmizi:
            self.acil_item.setBackground(QColor("white"))
            self.acil_item.setForeground(QColor("red"))
        else:
            self.acil_item.setBackground(QColor("#ff5252"))
            self.acil_item.setForeground(QColor("white"))
        self.kirmizi = not self.kirmizi


# Test amaçlı çalıştırmak istersen:
if __name__ == "__main__":
    import sys
    app = QApplication(sys.argv)
    pencere = KanBagisiSayfasi()
    pencere.show()
    sys.exit(app.exec_())
