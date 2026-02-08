from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QPushButton,
    QHBoxLayout, QSizePolicy, QFrame
)
from PyQt5.QtGui import QPixmap, QPalette, QBrush, QFont
from PyQt5.QtCore import Qt

from yardim_penceresi import YardimPenceresi
from tahlil import TahlilSayfasi
from asi_bilgileri import AsiBilgileri
from alerji_bilgileri import AlerjiBilgileri
from kullandigim_ilaclar import IlaclarSayfasi
from randevu import RandevuSayfasi
from rontgen import RontgenSayfasi  
from hastaliklarim import Hastaliklarim
from organ_bagisi import OrganBagisiSayfasi
from kan_bagisi import KanBagisiSayfasi

class AnaSayfa(QWidget):
    def __init__(self, ad, soyad, tc, boy, kilo):
        super().__init__()
        self.ad = ad
        self.soyad = soyad
        self.tc = tc
        self.boy = boy
        self.kilo = kilo

        self.setWindowTitle("e-Nabız - Ana Sayfa")
        self.setGeometry(200, 100, 1200, 700)
        self.setMinimumSize(1000, 600)
        self.setAutoFillBackground(True)
        self.set_background("arka_plan1.jpg")

        self.yardim_penceresi = None
        self.tahlil_penceresi = None
        self.asi_penceresi = None
        self.alerji_penceresi = None
        self.ilac_penceresi = None
        self.randevu_penceresi = None
        self.rontgen_penceresi = None
        self.hastaliklarim_penceresi = None
        self.organ_penceresi = None
        self.kan_penceresi = None

        self.init_ui()

    def resizeEvent(self, event):
        self.set_background("arka_plan1.jpg")

    def set_background(self, image_path):
        oImage = QPixmap(image_path)
        sImage = oImage.scaled(self.size(), Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)
        palette = QPalette()
        palette.setBrush(QPalette.Window, QBrush(sImage))
        self.setPalette(palette)

    def init_ui(self):
        ana_layout = QVBoxLayout(self)

        ust_cubuk = QHBoxLayout()
        baslik = QLabel("💊 e-Nabız'a Hoşgeldiniz")
        baslik.setFont(QFont("Segoe UI", 20, QFont.Bold))
        baslik.setStyleSheet("color: white; background-color: rgba(0,0,0,0.5); padding: 12px; border-radius: 12px;")
        baslik.setAlignment(Qt.AlignCenter)

        sikayet_btn = QPushButton("❗ Şikayet")
        sikayet_btn.setFixedSize(100, 30)
        sikayet_btn.setStyleSheet("""
            QPushButton {
                background-color: #ef9a9a;
                color: white;
                font-weight: bold;
                border-radius: 8px;
            }
            QPushButton:hover {
                background-color: #e57373;
            }
        """)

        ust_cubuk.addWidget(baslik)
        ust_cubuk.addStretch()
        ust_cubuk.addWidget(sikayet_btn)
        ana_layout.addLayout(ust_cubuk)

        orta_bolum = QHBoxLayout()

        sol_menu = QFrame()
        sol_menu.setStyleSheet("background-color: rgba(255, 255, 255, 0.85); border-radius: 15px;")
        sol_menu.setFixedWidth(220)

        sol_layout = QVBoxLayout()
        butonlar = [
            ("🫂 Yardım", self.ac_yardim_penceresi),
            ("🧪 Tahlillerim", self.ac_tahlil_penceresi),
            ("💉 Aşı Bilgilerim", self.ac_asi_penceresi),
            ("🧫 Alerji Bilgilerim", self.ac_alerji_penceresi),
            ("💊 Kullandığım İlaçlar", self.ac_ilac_penceresi),
            ("🗓️ Randevularım", self.ac_randevu_penceresi),
            ("🩻 Röntgenlerim", self.ac_rontgen_penceresi),
            ("🧬 Hastalıklarım", self.ac_hastaliklarim_penceresi),
            ("📇 Raporlarım", None)
        ]

        for ad, fonksiyon in butonlar:
            btn = QPushButton(ad)
            btn.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
            btn.setStyleSheet("""
                QPushButton {
                    background-color: #e0f7fa;
                    padding: 10px;
                    font-size: 13px;
                    border-radius: 10px;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background-color: #b2ebf2;
                }
            """)
            if fonksiyon:
                btn.clicked.connect(fonksiyon)
            sol_layout.addWidget(btn)

        sol_layout.addStretch()
        sol_menu.setLayout(sol_layout)

        icerik_kutusu = QFrame()
        icerik_kutusu.setFixedSize(580, 220)
        icerik_kutusu.setStyleSheet("background-color: rgba(255,255,255,0.88); border-radius: 20px;")
        icerik_layout = QVBoxLayout()

        # VKİ hesaplama
        try:
            boy_m = float(self.boy) / 100
            vki = round(float(self.kilo) / (boy_m ** 2), 1)
            durum = ""
            if vki < 18.5:
                durum = "Zayıf"
            elif vki < 25:
                durum = "Normal"
            elif vki < 30:
                durum = "Fazla Kilolu"
            else:
                durum = "Obez"
        except:
            vki = "-"
            durum = "Bilinmiyor"

        kullanici_etiket = QLabel(
            f"👤 Kullanıcı: {self.ad} {self.soyad}\n"
            f"🆔 TC: {self.tc}\n"
            f"📏 Boy: {self.boy} cm   ⚖️ Kilo: {self.kilo} kg\n"
            f"📊 VKİ: {vki} ({durum})"
        )
        kullanici_etiket.setFont(QFont("Segoe UI", 13))
        kullanici_etiket.setStyleSheet("color: #333;")

        saglik_ozet = QLabel("📋 Sağlığın başlangıcı hastalığı tanımaktır. (Miquel Cervantes).")
        saglik_ozet.setFont(QFont("Segoe UI", 12))
        saglik_ozet.setStyleSheet("color: #444;")

        icerik_layout.addWidget(kullanici_etiket)
        icerik_layout.addSpacing(10)
        icerik_layout.addWidget(saglik_ozet)
        icerik_kutusu.setLayout(icerik_layout)

        orta_bolum.addWidget(sol_menu)
        orta_bolum.addStretch()
        orta_bolum.addWidget(icerik_kutusu)
        orta_bolum.addStretch()

        ana_layout.addLayout(orta_bolum)

        alt_butonlar = QHBoxLayout()
        alt_butonlar.setAlignment(Qt.AlignCenter)
        alt_butonlar.setSpacing(50)

        organ_btn = QPushButton("🫀 Organ Bağışı Yap")
        organ_btn.setFixedSize(200, 45)
        organ_btn.setStyleSheet("""
            QPushButton {
                background-color: #f8bbd0;
                color: black;
                font-weight: bold;
                font-size: 15px;
                border-radius: 15px;
            }
            QPushButton:hover {
                background-color: #f48fb1;
            }
        """)
        organ_btn.clicked.connect(self.ac_organ_bagisi)

        kan_btn = QPushButton("🩸 Kan Bağışı Yap")
        kan_btn.setFixedSize(200, 45)
        kan_btn.setStyleSheet("""
            QPushButton {
                background-color: #c5e1a5;
                color: black;
                font-weight: bold;
                font-size: 15px;
                border-radius: 15px;
            }
            QPushButton:hover {
                background-color: #aed581;
            }
        """)
        kan_btn.clicked.connect(self.ac_kan_bagisi)

        alt_butonlar.addWidget(organ_btn)
        alt_butonlar.addWidget(kan_btn)

        ana_layout.addLayout(alt_butonlar)

    # Sayfa geçiş fonksiyonları
    def ac_yardim_penceresi(self):
        if self.yardim_penceresi is None:
            self.yardim_penceresi = YardimPenceresi()
        self.yardim_penceresi.show()

    def ac_tahlil_penceresi(self):
        if self.tahlil_penceresi is None:
            self.tahlil_penceresi = TahlilSayfasi()
        self.tahlil_penceresi.show()

    def ac_asi_penceresi(self):
        if self.asi_penceresi is None:
            self.asi_penceresi = AsiBilgileri()
        self.asi_penceresi.show()

    def ac_alerji_penceresi(self):
        if self.alerji_penceresi is None:
            self.alerji_penceresi = AlerjiBilgileri()
        self.alerji_penceresi.show()

    def ac_ilac_penceresi(self):
        if self.ilac_penceresi is None:
            self.ilac_penceresi = IlaclarSayfasi()
        self.ilac_penceresi.show()

    def ac_randevu_penceresi(self):
        if self.randevu_penceresi is None:
            self.randevu_penceresi = RandevuSayfasi()
        self.randevu_penceresi.show()

    def ac_rontgen_penceresi(self):
        if self.rontgen_penceresi is None:
            self.rontgen_penceresi = RontgenSayfasi()
        self.rontgen_penceresi.show()

    def ac_hastaliklarim_penceresi(self):
        if self.hastaliklarim_penceresi is None:
            self.hastaliklarim_penceresi = Hastaliklarim()
        self.hastaliklarim_penceresi.show()

    def ac_organ_bagisi(self):
        if self.organ_penceresi is None:
            self.organ_penceresi = OrganBagisiSayfasi()
        self.organ_penceresi.show()

    def ac_kan_bagisi(self):
        if self.kan_penceresi is None:
            self.kan_penceresi = KanBagisiSayfasi()
        self.kan_penceresi.show()
