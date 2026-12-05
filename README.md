# Pardus LGS Akıllı Tahta Widget'ı

8. sınıf öğrencileri ve akıllı tahtalar (Pardus ETAP & Windows) için tasarlanmış, harici paket gerektirmeyen hafif ve modern masaüstü widget'ı.

## Özellikler

- **Uygulama İçi Görsel Düzenleyici (⚙ Ayarlar):** Hiç kod veya JSON düzenlemeden sınıf adını, okul adını, LGS tarihini, haftalık ders programını (Pzt–Cum) ve zil saatlerini doğrudan arayüzden değiştirebilirsiniz.
- **LGS Geri Sayım Sayacı:** Sınava kalan gün, saat, dakika ve saniyeyi tek satırda canlı gösterir.
- **Canlı Ders Programı & Zil Takibi:** Aktif dersi vurgular, teneffüse veya öğle arasına kaç dakika kaldığını gösterir; Pazartesi–Perşembe ve Cuma için ayrı zil saatlerini destekler.
- **Günün Formülü & Motivasyon:** 8. sınıf LGS müfredatından hızlı formül kartları ve günlük motivasyon sözleri içerir.
- **Akıllı Tahta Dostu:** Sürüklenebilir çerçevesiz pencere, **Üstte Tut** sabitleme ve ders anlatırken ekranı kaplamayan **Mini Mod**.
- **Sıfır Harici Bağımlılık:** Pardus'ta hazır gelen `python3-gi` (GTK3), Windows'ta hazır gelen `tkinter` ile çalışır.

## Klasör Yapısı

```text
pardus-lgs-widget/
├── pardus/
│   ├── lgs_tahta_widget.py          # Pardus / Pardus ETAP (GTK3) sürümü
│   ├── kurulum.sh                   # Kalıcı kurulum + açılışta otomatik başlatma
│   └── kaldir.sh                    # Kaldırma betiği
├── windows/
│   └── lgs_tahta_widget_windows.py  # Windows (Tkinter) sürümü
├── ayarlar.example.json             # Örnek başlangıç ayarları
├── LICENSE
└── README.md
```

## Kurulum ve Çalıştırma

### Pardus / Pardus ETAP (Akıllı Tahta)

1. Depoyu indirin (veya flash bellek ile tahtaya kopyalayın).
2. `pardus` klasöründe uçbirim (Terminal) açın ve kalıcı kurulumu başlatın:

```bash
bash kurulum.sh
```

Kurulum yönetici (`sudo`) şifresi istemez. Widget'ı `~/.local/share/lgs-tahta-widget` klasörüne kopyalar, Masaüstü'ne kısayol oluşturur, tahta her açıldığında otomatik başlamasını sağlar ve anında açar. Kurulumdan sonra flash belleği çıkarabilirsiniz.

Kaldırmak için:

```bash
bash kaldir.sh
```

### Windows

Python 3 yüklüyse ek kurulum gerekmez:

```powershell
python windows/lgs_tahta_widget_windows.py
```

Siyah komut penceresi olmadan çift tıklayarak açmak için dosya uzantısını `.pyw` olarak değiştirebilirsiniz.

## Kendi Sınıfına Göre Özelleştirme

Widget üzerindeki **⚙ (Ayarlar)** butonuna tıklayarak 3 sekmeden her şeyi düzenleyebilirsiniz:

1. **Genel:** Sınıf adı, okul adı ve LGS sınav tarihi/saati.
2. **Ders Programı:** Pazartesi'den Cuma'ya her günün 7 dersini ve isteğe bağlı öğretmen kısaltmasını düzenleyin.
3. **Zil Saatleri:** Hafta içi (Pzt–Per) ve Cuma için ayrı ders başlangıç/bitiş saatlerini girin.

Kaydettiğinizde ayarlar yerel `ayarlar.json` dosyasına yazılır ve widget anında güncellenir.

## Lisans

Bu proje [MIT Lisansı](LICENSE) ile lisanslanmıştır.
