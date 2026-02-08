# e-Nabız Benzeri Masaüstü Uygulaması (PyQt5)

Bu proje, e-Nabız benzeri bir masaüstü sağlık uygulamasının arayüz ve sayfa akışını örneklemek amacıyla geliştirilmiştir.
Giriş ekranı, ana sayfa ve farklı modüllere (randevu, kan bağışı, organ bağışı, hastalıklarım vb.) geçiş yapısı içerir.

## Özellikler
- Giriş ekranı (kayıt/giriş akışı)
- Ana sayfa üzerinden modüllere geçiş
- Sayfalar için görsel arka planlar ve kart/buton temelli tasarım
- Modüler dosya yapısı (her ekran ayrı dosya/klasör mantığıyla)

## Kullanılan Teknolojiler
- Python
- PyQt5
- SQLite (kullanicilar.db)

## Proje Yapısı (genel)
- `giris_ekrani.py`: giriş/kayıt ekranı
- `ana_sayfa.py`: ana panel ve sayfalara yönlendirme
- `kullanicilar.db`: kullanıcı verileri (SQLite)
- `arka_plan*.jpg`: arka plan görselleri
- diğer `.py` dosyaları: ilgili modül ekranları (kan bağışı, organ bağışı, hastalıklarım vb.)

## Çalıştırma
> Not: PyQt5 kurulu olmalıdır.

```bash
pip install pyqt5
python giris_ekrani.py
