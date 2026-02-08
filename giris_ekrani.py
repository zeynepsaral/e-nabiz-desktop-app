import sys 
import sqlite3
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit, QPushButton,
    QVBoxLayout, QHBoxLayout, QTabWidget, QFormLayout, QFrame,
    QSizePolicy, QMessageBox, QCheckBox
)
from PyQt5.QtGui import QFont, QPixmap, QPalette, QBrush
from PyQt5.QtCore import Qt

from ana_sayfa import AnaSayfa  # ← Dinamik geçiş için gerekli


class GirisKayitEkrani(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("e-Nabız - Giriş / Kayıt")
        self.setGeometry(300, 100, 1000, 650)
        self.setMinimumSize(900, 550)
        self.setAutoFillBackground(True)
        self.veritabani_olustur()
        self.init_ui()

    def resizeEvent(self, event):
        self.set_background("arka_plan.jpg")

    def set_background(self, image_path):
        oImage = QPixmap(image_path)
        sImage = oImage.scaled(self.size(), Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)
        palette = QPalette()
        palette.setBrush(QPalette.Window, QBrush(sImage))
        self.setPalette(palette)

    def veritabani_olustur(self):
        conn = sqlite3.connect("kullanicilar.db")
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS kullanicilar (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tc TEXT UNIQUE NOT NULL,
                ad TEXT NOT NULL,
                soyad TEXT NOT NULL,
                telefon TEXT,
                sifre TEXT NOT NULL,
                boy INTEGER,
                kilo INTEGER
            )
        """)
        conn.commit()
        conn.close()

    def init_ui(self):
        layout = QVBoxLayout()

        # ÜST BAŞLIK VE TEMA BUTONU
        header = QHBoxLayout()
        title = QLabel("💊 e-Nabız Giriş Paneli")
        title.setFont(QFont("Segoe UI", 22, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("color: white; background-color: rgba(0,0,0,0.6); padding: 12px; border-radius: 12px;")

        tema_btn = QPushButton("🎨 Tema Değiştir")
        tema_btn.setFixedWidth(150)
        tema_btn.setStyleSheet("padding: 8px; font-weight: bold; border-radius: 10px;")
        tema_btn.clicked.connect(self.tema_degistir)

        header.addWidget(title)
        header.addWidget(tema_btn, alignment=Qt.AlignRight)

        tab_widget = QTabWidget()
        tab_widget.setStyleSheet("""
            QTabBar::tab {
                font-weight: bold;
                font-size: 15px;
                padding: 12px 40px;
                min-width: 160px;
            }
            QTabBar::tab:selected {
                background-color: #f0f0f0;
                border-top-left-radius: 10px;
                border-top-right-radius: 10px;
            }
            QTabWidget::pane {
                background-color: rgba(255, 255, 255, 0.95);
                border-radius: 15px;
            }
        """)
        tab_widget.addTab(self.create_login_tab(), "🔐 Giriş Yap")
        tab_widget.addTab(self.create_register_tab(), "📝 Kayıt Ol")

        form_frame = QFrame()
        form_frame.setStyleSheet("background-color: rgba(240, 255, 250, 0.9); border-radius: 20px;")
        form_layout = QVBoxLayout()
        form_layout.addWidget(tab_widget)
        form_layout.setContentsMargins(40, 40, 40, 40)
        form_frame.setLayout(form_layout)

        layout.addLayout(header)
        layout.addStretch()
        layout.addWidget(form_frame, alignment=Qt.AlignCenter)
        layout.addStretch()
        self.setLayout(layout)

    def create_login_tab(self):
        tab = QWidget()
        form = QFormLayout()

        self.tc_giris = QLineEdit()
        self.tc_giris.setPlaceholderText("T.C. Kimlik No")
        self.sifre_giris = QLineEdit()
        self.sifre_giris.setPlaceholderText("Şifre")
        self.sifre_giris.setEchoMode(QLineEdit.Password)

        self.robot_check = QCheckBox("🤖 Ben robot değilim")

        giris_buton = QPushButton("➡️ Giriş Yap")
        giris_buton.setStyleSheet("""
            QPushButton {
                background-color: #b2dfdb;
                border-radius: 10px;
                font-weight: bold;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #80cbc4;
            }
        """)
        giris_buton.clicked.connect(self.giris_yap)

        form.addRow("🆔 T.C. Kimlik No:", self.tc_giris)
        form.addRow("🔒 Şifre:", self.sifre_giris)
        form.addRow("", self.robot_check)
        form.addRow("", giris_buton)

        tab.setLayout(form)
        return tab

    def create_register_tab(self):
        tab = QWidget()
        form = QFormLayout()

        self.tc_kayit = QLineEdit()
        self.ad_kayit = QLineEdit()
        self.soyad_kayit = QLineEdit()
        self.tel_kayit = QLineEdit()
        self.boy_kayit = QLineEdit()
        self.kilo_kayit = QLineEdit()
        self.sifre_kayit = QLineEdit()
        self.sifre_kayit.setEchoMode(QLineEdit.Password)
        self.sifre_tekrar = QLineEdit()
        self.sifre_tekrar.setEchoMode(QLineEdit.Password)

        kayit_buton = QPushButton("✅ Kayıt Ol")
        kayit_buton.setStyleSheet("""
            QPushButton {
                background-color: #90caf9;
                border-radius: 10px;
                font-weight: bold;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #64b5f6;
            }
        """)
        kayit_buton.clicked.connect(self.kayit_ol)

        form.addRow("🆔 T.C. Kimlik No:", self.tc_kayit)
        form.addRow("👤 Ad:", self.ad_kayit)
        form.addRow("👥 Soyad:", self.soyad_kayit)
        form.addRow("📞 Telefon:", self.tel_kayit)
        form.addRow("📏 Boy (cm):", self.boy_kayit)
        form.addRow("⚖️ Kilo (kg):", self.kilo_kayit)
        form.addRow("🔒 Şifre:", self.sifre_kayit)
        form.addRow("🔒 Şifre (Tekrar):", self.sifre_tekrar)
        form.addRow("", kayit_buton)

        tab.setLayout(form)
        return tab

    def giris_yap(self):
        tc = self.tc_giris.text()
        sifre = self.sifre_giris.text()

        if not self.robot_check.isChecked():
            QMessageBox.warning(self, "Doğrulama", "Lütfen robot olmadığınızı işaretleyin.")
            return

        conn = sqlite3.connect("kullanicilar.db")
        cursor = conn.cursor()
        cursor.execute("SELECT ad, soyad, boy, kilo FROM kullanicilar WHERE tc=? AND sifre=?", (tc, sifre))
        sonuc = cursor.fetchone()
        conn.close()

        if sonuc:
            ad, soyad, boy, kilo = sonuc
            QMessageBox.information(self, "Giriş Başarılı", f"👋 Hoş geldin {ad} {soyad}!")
            self.ana_sayfa = AnaSayfa(ad, soyad, tc, boy, kilo)
            self.ana_sayfa.show()
            self.close()
        else:
            QMessageBox.warning(self, "Hatalı Giriş", "Bilgiler hatalı. Lütfen tekrar deneyin.")

    def kayit_ol(self):
        tc = self.tc_kayit.text()
        ad = self.ad_kayit.text()
        soyad = self.soyad_kayit.text()
        tel = self.tel_kayit.text()
        boy = self.boy_kayit.text()
        kilo = self.kilo_kayit.text()
        sifre = self.sifre_kayit.text()
        sifre_tekrar = self.sifre_tekrar.text()

        if not (tc and ad and soyad and tel and boy and kilo and sifre and sifre_tekrar):
            QMessageBox.warning(self, "Eksik Bilgi", "Lütfen tüm alanları doldurunuz.")
            return

        if sifre != sifre_tekrar:
            QMessageBox.warning(self, "Şifre Hatası", "Şifreler uyuşmuyor.")
            return

        try:
            conn = sqlite3.connect("kullanicilar.db")
            cursor = conn.cursor()
            cursor.execute("INSERT INTO kullanicilar (tc, ad, soyad, telefon, sifre, boy, kilo) VALUES (?, ?, ?, ?, ?, ?, ?)",
                           (tc, ad, soyad, tel, sifre, int(boy), int(kilo)))
            conn.commit()
            conn.close()
            QMessageBox.information(self, "Başarılı", "Kayıt tamamlandı. Giriş yapabilirsiniz.")
            self.ana_sayfa = AnaSayfa(ad, soyad, tc, int(boy), int(kilo))
            self.ana_sayfa.show()
            self.close()
        except sqlite3.IntegrityError:
            QMessageBox.warning(self, "Hata", "Bu T.C. numarasıyla zaten kayıtlı bir kullanıcı var.")

    def tema_degistir(self):
        mevcut = self.styleSheet()
        if "background-color: #222;" in mevcut:
            self.setStyleSheet("")  # Açık tema
        else:
            self.setStyleSheet("QWidget { background-color: #222; color: white; }")  # Koyu tema


if __name__ == "__main__":
    app = QApplication(sys.argv)
    pencere = GirisKayitEkrani()
    pencere.show()
    sys.exit(app.exec_())
