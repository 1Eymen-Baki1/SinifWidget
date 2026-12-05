#!/usr/bin/env bash
set -e

APP_DIR="$HOME/.local/share/lgs-tahta-widget"

pkill -f "$APP_DIR/lgs_tahta_widget.py" 2>/dev/null || true
rm -rf "$APP_DIR"
rm -f "$HOME/.local/share/applications/lgs-tahta-widget.desktop"
rm -f "$HOME/.config/autostart/lgs-tahta-widget.desktop"
rm -f "$HOME/Masaüstü/LGS-Tahta-Widget.desktop" "$HOME/Desktop/LGS-Tahta-Widget.desktop"

echo "LGS Akıllı Tahta Widget'ı kaldırıldı."
