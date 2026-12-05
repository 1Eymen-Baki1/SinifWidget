#!/usr/bin/env bash
set -e

APP_DIR="$HOME/.local/share/lgs-tahta-widget"
DESKTOP_DIR="$HOME/.local/share/applications"
AUTOSTART_DIR="$HOME/.config/autostart"
HERE="$(cd "$(dirname "$0")" && pwd)"
SCRIPT_SRC="$HERE/lgs_tahta_widget.py"

if [ ! -f "$SCRIPT_SRC" ]; then
  echo "HATA: lgs_tahta_widget.py dosyası kurulum.sh ile aynı klasörde bulunamadı!"
  exit 1
fi

echo "LGS Akıllı Tahta Widget'ı kuruluyor..."

mkdir -p "$APP_DIR" "$DESKTOP_DIR" "$AUTOSTART_DIR"
cp "$SCRIPT_SRC" "$APP_DIR/lgs_tahta_widget.py"
chmod +x "$APP_DIR/lgs_tahta_widget.py"

if [ -f "$HERE/../ayarlar.example.json" ] && [ ! -f "$APP_DIR/ayarlar.json" ]; then
  cp "$HERE/../ayarlar.example.json" "$APP_DIR/ayarlar.json"
fi

cat > "$DESKTOP_DIR/lgs-tahta-widget.desktop" << EOF
[Desktop Entry]
Type=Application
Name=LGS Akıllı Tahta Widget
Comment=8. Sınıf LGS Geri Sayım ve Ders Programı
Exec=python3 $APP_DIR/lgs_tahta_widget.py
Icon=accessories-clock
Terminal=false
Categories=Education;Utility;
EOF

cat > "$AUTOSTART_DIR/lgs-tahta-widget.desktop" << EOF
[Desktop Entry]
Type=Application
Name=LGS Akıllı Tahta Widget
Comment=Tahta açılışında otomatik başlar
Exec=bash -c "sleep 4 && python3 $APP_DIR/lgs_tahta_widget.py"
Icon=accessories-clock
Terminal=false
X-GNOME-Autostart-enabled=true
OnlyShowIn=GNOME;XFCE;KDE;MATE;X-Cinnamon;LXDE;LXQt;
EOF

for MASA in "$HOME/Masaüstü" "$HOME/Desktop"; do
  if [ -d "$MASA" ]; then
    cp "$DESKTOP_DIR/lgs-tahta-widget.desktop" "$MASA/LGS-Tahta-Widget.desktop"
    chmod +x "$MASA/LGS-Tahta-Widget.desktop"
  fi
done

pkill -f "$APP_DIR/lgs_tahta_widget.py" 2>/dev/null || true
nohup python3 "$APP_DIR/lgs_tahta_widget.py" >/dev/null 2>&1 &

echo ""
echo "Kurulum tamamlandı ve widget başlatıldı!"
echo "Sınıf bilgilerini ve ders programını widget üzerindeki Ayarlar (⚙) butonundan düzenleyebilirsiniz."
