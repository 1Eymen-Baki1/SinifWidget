#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
8. Sınıf LGS Akıllı Tahta Widget'ı — 8. Sınıf LGS (Pardus / Pardus ETAP Sürümü)
Python 3 + GTK3 (Pardus ve Pardus ETAP'ta hazır gelen python3-gi ile ek paket gerekmez).

Özellikler:
- Kompakt, yuvarlatılmış köşeli obsidian/zinc masaüstü widget tasarımı
- Tek satır LGS Geri Sayım Sayacı (2027-06-06 09:30, Ayarlardan düzenlenebilir)
- 8A 35 saatlik güncel ders programı (Pzt–Per ve Cuma özel zil saatleri)
- Canlı ders / teneffüs / öğle arası kalan süre göstergesi ve Pzt–Cum sekmeleri
- Günün LGS Formülü + Motivasyon kartı
- Dokunmatik sürükleme, Üstte Tut (Pin) ve tek tıkla Mini Mod
"""

import json
import random
from datetime import datetime, timedelta
from pathlib import Path

import gi

gi.require_version("Gtk", "3.0")
from gi.repository import Gdk, GLib, Gtk  # noqa: E402

APP_DIR = Path(__file__).resolve().parent
CONFIG_PATH = APP_DIR / "ayarlar.json"

DEFAULT_CONFIG = {
    "okul_adi": "8. Sınıf LGS",
    "sinif_adi": "8/A",
    "lgs_tarihi": "2027-06-06 09:30",
    "ustte_tut": False,
    "ders_saatleri_haftaici": [
        {
            "baslangic": "08:30",
            "bitis": "09:10"
        },
        {
            "baslangic": "09:20",
            "bitis": "10:00"
        },
        {
            "baslangic": "10:10",
            "bitis": "10:50"
        },
        {
            "baslangic": "11:00",
            "bitis": "11:40"
        },
        {
            "baslangic": "11:50",
            "bitis": "12:30"
        },
        {
            "baslangic": "13:30",
            "bitis": "14:10"
        },
        {
            "baslangic": "14:20",
            "bitis": "15:00"
        }
    ],
    "ders_saatleri_cuma": [
        {
            "baslangic": "08:30",
            "bitis": "09:10"
        },
        {
            "baslangic": "09:20",
            "bitis": "10:00"
        },
        {
            "baslangic": "10:10",
            "bitis": "10:50"
        },
        {
            "baslangic": "11:00",
            "bitis": "11:40"
        },
        {
            "baslangic": "11:50",
            "bitis": "12:30"
        },
        {
            "baslangic": "13:45",
            "bitis": "14:25"
        },
        {
            "baslangic": "14:35",
            "bitis": "15:15"
        }
    ],
    "ders_programi": [
        [
            [
                "Türkçe",
                ""
            ],
            [
                "Türkçe",
                ""
            ],
            [
                "Matematik",
                ""
            ],
            [
                "Matematik",
                ""
            ],
            [
                "Fen Bilimleri",
                ""
            ],
            [
                "İngilizce",
                ""
            ],
            [
                "T.C. İnkılap Tarihi",
                ""
            ]
        ],
        [
            [
                "Matematik",
                ""
            ],
            [
                "Matematik",
                ""
            ],
            [
                "Fen Bilimleri",
                ""
            ],
            [
                "Fen Bilimleri",
                ""
            ],
            [
                "Türkçe",
                ""
            ],
            [
                "Din Kültürü",
                ""
            ],
            [
                "Görsel Sanatlar",
                ""
            ]
        ],
        [
            [
                "Türkçe",
                ""
            ],
            [
                "Türkçe",
                ""
            ],
            [
                "İngilizce",
                ""
            ],
            [
                "İngilizce",
                ""
            ],
            [
                "Matematik",
                ""
            ],
            [
                "T.C. İnkılap Tarihi",
                ""
            ],
            [
                "Beden Eğitimi",
                ""
            ]
        ],
        [
            [
                "Fen Bilimleri",
                ""
            ],
            [
                "Fen Bilimleri",
                ""
            ],
            [
                "Matematik",
                ""
            ],
            [
                "Türkçe",
                ""
            ],
            [
                "İngilizce",
                ""
            ],
            [
                "Din Kültürü",
                ""
            ],
            [
                "Müzik",
                ""
            ]
        ],
        [
            [
                "Türkçe",
                ""
            ],
            [
                "T.C. İnkılap Tarihi",
                ""
            ],
            [
                "Matematik",
                ""
            ],
            [
                "Fen Bilimleri",
                ""
            ],
            [
                "İngilizce",
                ""
            ],
            [
                "Teknoloji Tasarım",
                ""
            ],
            [
                "Rehberlik",
                ""
            ]
        ]
    ],
    "formuller": [
        [
            "Mat · Üslü",
            "aᵐ·aⁿ = aᵐ⁺ⁿ  |  aᵐ/aⁿ = aᵐ⁻ⁿ  |  (aᵐ)ⁿ = aᵐ·ⁿ"
        ],
        [
            "Mat · Karekök",
            "√(a²·b) = a√b  |  a√b·c√d = (a·c)√(b·d)"
        ],
        [
            "Mat · Özdeşlik",
            "(a±b)² = a² ± 2ab + b²"
        ],
        [
            "Mat · İki Kare Farkı",
            "a² − b² = (a − b)(a + b)"
        ],
        [
            "Mat · Eğim",
            "m = Dikey Uzunluk / Yatay Uzunluk"
        ],
        [
            "Mat · Pisagor",
            "Dik üçgen hipotenüs: a² + b² = c²"
        ],
        [
            "Mat · Olasılık",
            "P(A) = İstenen / Tüm Olası Durumlar"
        ],
        [
            "Mat · Silindir",
            "Alan = 2πr² + 2πrh  |  Hacim = πr²h"
        ],
        [
            "Fen · Katı Basıncı",
            "P = G / S  (Ağırlık ↑ artar, alan ↑ azalır)"
        ],
        [
            "Fen · Sıvı Basıncı",
            "P = h · d · g  (Derinlik ve yoğunluk)"
        ],
        [
            "Fen · DNA",
            "A = T (2'li bağ)  |  G = C (3'lü bağ)"
        ],
        [
            "Fen · Basit Makine",
            "Kuvvet × Kuvvet Kolu = Yük × Yük Kolu"
        ],
        [
            "Fen · Asit / Baz",
            "0–7 Asit (Kırmızı)  |  7–14 Baz (Mavi)"
        ],
        [
            "Fen · Isı",
            "Q = m · c · ΔT"
        ],
        [
            "Türkçe · Fiilimsi",
            "İsim: -ma,-ış,-mak | Sıfat: -an,-ası,-mez,-ar,-dik,-ecek,-miş"
        ],
        [
            "İngilizce · LGS",
            "Prefer V-ing to V-ing | Would rather V1 than V1"
        ]
    ],
    "motivasyonlar": [
        "Her gün çözülen düzenli sorular, sınav günü en büyük özgüvenindir.",
        "Başarı tek büyük adımdan değil, her gün atılan küçük adımlardan doğar.",
        "Yapamadığın her soru, sınavda doğru yapacağın yeni bir fırsattır.",
        "Bugün zor gelen konu, yarın en hızlı çözdüğün soru olacak.",
        "Odaklan, planla, uygula: LGS bir hız değil, istikrar yarışıdır.",
        "Hata yapmaktan korkma; nedenini öğrenmeden geçmekten kork.",
        "Bir saatlik verimli çalışma, saatlerce dağılmış dikkatten değerlidir.",
        "Küçük ilerlemeler bile ilerlemedir. İstikrarını bozmadan devam et."
    ]
}
GUN_KISA = ["Pzt", "Sal", "Çar", "Per", "Cum"]

CSS_STYLES = b"""
window.widget-win {
    background-color: transparent;
    font-family: "Noto Sans", "DejaVu Sans", sans-serif;
}

.shell {
    background-color: rgba(17, 17, 20, 0.96);
    border: 1px solid #3f3f46;
    border-radius: 16px;
    padding: 8px;
}

.shell-pinned {
    border-color: #785016;
}

.header-bar {
    padding: 2px 4px 6px 4px;
}

.badge {
    background-color: #261c0c;
    color: #f59e0b;
    border: 1px solid #5c4012;
    border-radius: 6px;
    padding: 2px 6px;
    font-size: 11px;
    font-weight: 700;
}

.school-title {
    color: #fafafa;
    font-size: 12px;
    font-weight: 700;
    padding-left: 4px;
}

.clock-lbl {
    color: #a1a1aa;
    font-family: "DejaVu Sans Mono", monospace;
    font-size: 12px;
    font-weight: 700;
    padding-right: 4px;
}

.hdr-btn {
    background-color: transparent;
    background-image: none;
    color: #71717a;
    border: 1px solid transparent;
    border-radius: 7px;
    padding: 2px 6px;
    min-height: 22px;
    min-width: 22px;
    font-size: 11px;
    font-weight: 700;
    box-shadow: none;
}

.hdr-btn:hover {
    background-color: #222227;
    color: #fafafa;
}

.hdr-btn-active {
    background-color: #261c0c;
    color: #f59e0b;
    border-color: #5c4012;
}

.hdr-close:hover {
    background-color: #3b1518;
    color: #fca5a5;
}

.card {
    background-color: #18181b;
    border: 1px solid #27272a;
    border-radius: 12px;
    padding: 8px 10px;
}

.muted-cap {
    color: #71717a;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 0.5px;
}

.lgs-days {
    color: #f59e0b;
    font-family: "DejaVu Sans Mono", monospace;
    font-size: 18px;
    font-weight: 800;
}

.lgs-hms {
    color: #fafafa;
    font-family: "DejaVu Sans Mono", monospace;
    font-size: 15px;
    font-weight: 700;
}

.lgs-target {
    color: #71717a;
    font-family: "DejaVu Sans Mono", monospace;
    font-size: 10px;
}

.status-bar {
    background-color: #111114;
    border: 1px solid #27272a;
    border-radius: 8px;
    padding: 5px 8px;
}

.status-bar-live {
    background-color: #0d261e;
    border-color: #14532d;
}

.status-dot {
    color: #71717a;
    font-size: 9px;
}

.status-dot-live {
    color: #10b981;
}

.status-txt {
    color: #a1a1aa;
    font-size: 11px;
    font-weight: 600;
}

.status-txt-live {
    color: #d1fae5;
}

.status-rem {
    color: #fafafa;
    font-family: "DejaVu Sans Mono", monospace;
    font-size: 11px;
    font-weight: 700;
}

.tab-strip {
    background-color: #111114;
    border: 1px solid #27272a;
    border-radius: 8px;
    padding: 2px;
}

.day-tab {
    background-color: transparent;
    background-image: none;
    color: #a1a1aa;
    border: none;
    border-radius: 6px;
    padding: 3px 0;
    min-height: 22px;
    font-size: 11px;
    font-weight: 700;
    box-shadow: none;
}

.day-tab:hover {
    color: #fafafa;
}

.day-tab-active {
    background-color: #fafafa;
    color: #09090b;
}

.lesson-row {
    padding: 2px 5px;
    border-radius: 6px;
}

.lesson-row-active {
    background-color: #0d261e;
    border: 1px solid #14532d;
}

.l-idx {
    color: #71717a;
    font-family: "DejaVu Sans Mono", monospace;
    font-size: 10px;
    font-weight: 700;
}

.l-idx-active {
    color: #10b981;
}

.l-time {
    color: #71717a;
    font-family: "DejaVu Sans Mono", monospace;
    font-size: 10px;
}

.l-time-active {
    color: #a7f3d0;
}

.l-name {
    color: #fafafa;
    font-size: 11px;
}

.l-name-active {
    font-weight: 700;
}

.l-teacher {
    color: #71717a;
    font-family: "DejaVu Sans Mono", monospace;
    font-size: 10px;
}

.l-teacher-active {
    color: #a7f3d0;
}

.sep-line {
    background-color: #27272a;
    min-height: 1px;
}

.formula-subj {
    color: #f59e0b;
    font-size: 10px;
    font-weight: 700;
}

.formula-txt {
    color: #fafafa;
    font-family: "DejaVu Sans Mono", monospace;
    font-size: 11px;
    font-weight: 700;
}

.quote-txt {
    color: #a1a1aa;
    font-size: 11px;
    font-style: italic;
}

.swap-btn {
    background-color: #111114;
    background-image: none;
    color: #a1a1aa;
    border: 1px solid #27272a;
    border-radius: 6px;
    padding: 1px 6px;
    min-height: 20px;
    min-width: 20px;
    font-size: 10px;
    font-weight: 700;
    box-shadow: none;
}

.swap-btn:hover {
    background-color: #2a2a31;
    color: #fafafa;
}

.mini-lgs {
    color: #f59e0b;
    font-family: "DejaVu Sans Mono", monospace;
    font-size: 12px;
    font-weight: 700;
}

.mini-sched {
    color: #fafafa;
    font-size: 11px;
    font-weight: 700;
}
"""


def load_config():
    if not CONFIG_PATH.exists():
        save_config(DEFAULT_CONFIG)
        return json.loads(json.dumps(DEFAULT_CONFIG))
    try:
        with open(CONFIG_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
        merged = json.loads(json.dumps(DEFAULT_CONFIG))
        merged.update(data)
        return merged
    except Exception:
        return json.loads(json.dumps(DEFAULT_CONFIG))


def save_config(cfg):
    try:
        with open(CONFIG_PATH, "w", encoding="utf-8") as f:
            json.dump(cfg, f, ensure_ascii=False, indent=2)
    except Exception:
        pass


class PardusLGSWidget(Gtk.Window):
    def __init__(self):
        super().__init__(title="8. Sınıf LGS Akıllı Tahta Widget")
        self.cfg = load_config()
        self.is_mini = False
        self.always_on_top = bool(self.cfg.get("ustte_tut", False))

        today_wd = datetime.now().weekday()
        self.selected_day = today_wd if today_wd < 5 else 0
        self.day_buttons = []

        doy = datetime.now().timetuple().tm_yday
        self.formula_idx = doy % max(1, len(self.cfg["formuller"]))
        self.quote_idx = doy % max(1, len(self.cfg["motivasyonlar"]))
        self._last_sched_min = None
        self._mini_sched = ""

        self.get_style_context().add_class("widget-win")
        self.set_decorated(False)
        self.set_resizable(False)
        self.set_default_size(320, -1)
        self.set_keep_above(self.always_on_top)
        self.set_skip_taskbar_hint(False)

        # Şeffaf yuvarlatılmış pencere desteği (Pardus compositor)
        screen = self.get_screen()
        visual = screen.get_rgba_visual()
        if visual is not None and screen.is_composited():
            self.set_visual(visual)
        self.set_app_paintable(True)

        self._apply_css()
        self._build_ui()
        self._position_top_right()

        self._render_schedule()
        self._refresh_formula()
        self._refresh_quote()
        self._tick()
        GLib.timeout_add(1000, self._tick)

    def _apply_css(self):
        provider = Gtk.CssProvider()
        provider.load_from_data(CSS_STYLES)
        Gtk.StyleContext.add_provider_for_screen(
            Gdk.Screen.get_default(),
            provider,
            Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION,
        )

    def _position_top_right(self):
        display = Gdk.Display.get_default()
        monitor = display.get_primary_monitor() or display.get_monitor(0)
        if monitor:
            geom = monitor.get_geometry()
            self.move(max(16, geom.x + geom.width - 344), geom.y + 24)

    @staticmethod
    def _short_title(name: str) -> str:
        return name if len(name) <= 16 else name[:15].rstrip() + "…"

    def _build_ui(self):
        self.shell = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        self.shell.get_style_context().add_class("shell")
        if self.always_on_top:
            self.shell.get_style_context().add_class("shell-pinned")
        self.add(self.shell)

        # --- Sürüklenebilir Başlık ---
        drag_box = Gtk.EventBox()
        drag_box.connect("button-press-event", self._on_drag)
        self.shell.pack_start(drag_box, False, False, 0)

        header = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=4)
        header.get_style_context().add_class("header-bar")
        drag_box.add(header)

        self.badge_lbl = Gtk.Label(label=self.cfg.get("sinif_adi", "8/A"))
        self.badge_lbl.get_style_context().add_class("badge")
        header.pack_start(self.badge_lbl, False, False, 0)

        self.title_lbl = Gtk.Label(label=self._short_title(self.cfg.get("okul_adi", "8. Sınıf LGS")))
        self.title_lbl.get_style_context().add_class("school-title")
        self.title_lbl.set_xalign(0)
        header.pack_start(self.title_lbl, True, True, 0)

        self.clock_lbl = Gtk.Label(label="00:00")
        self.clock_lbl.get_style_context().add_class("clock-lbl")
        header.pack_start(self.clock_lbl, False, False, 0)

        self.pin_btn = Gtk.Button(label="Üst")
        self.pin_btn.get_style_context().add_class("hdr-btn")
        if self.always_on_top:
            self.pin_btn.get_style_context().add_class("hdr-btn-active")
        self.pin_btn.connect("clicked", self._toggle_pin)
        header.pack_start(self.pin_btn, False, False, 0)

        self.mini_btn = Gtk.Button(label="—")
        self.mini_btn.get_style_context().add_class("hdr-btn")
        self.mini_btn.connect("clicked", self._toggle_mini)
        header.pack_start(self.mini_btn, False, False, 0)

        cfg_btn = Gtk.Button(label="⚙")
        cfg_btn.get_style_context().add_class("hdr-btn")
        cfg_btn.connect("clicked", self._open_settings)
        header.pack_start(cfg_btn, False, False, 0)

        close_btn = Gtk.Button(label="✕")
        close_btn.get_style_context().add_class("hdr-btn")
        close_btn.get_style_context().add_class("hdr-close")
        close_btn.connect("clicked", Gtk.main_quit)
        header.pack_start(close_btn, False, False, 0)

        # --- Mini Hap Modu ---
        self.mini_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        self.mini_box.set_margin_start(4)
        self.mini_box.set_margin_end(4)
        self.mini_box.set_margin_bottom(2)
        self.mini_lgs_lbl = Gtk.Label(label="LGS --g")
        self.mini_lgs_lbl.get_style_context().add_class("mini-lgs")
        self.mini_box.pack_start(self.mini_lgs_lbl, False, False, 0)

        sep_dot = Gtk.Label(label="·")
        sep_dot.get_style_context().add_class("muted-cap")
        self.mini_box.pack_start(sep_dot, False, False, 0)

        self.mini_sched_lbl = Gtk.Label(label="Yükleniyor")
        self.mini_sched_lbl.get_style_context().add_class("mini-sched")
        self.mini_sched_lbl.set_xalign(0)
        self.mini_box.pack_start(self.mini_sched_lbl, True, True, 0)
        self.shell.pack_start(self.mini_box, False, False, 0)

        # --- Ana İçerik ---
        self.body = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        self.shell.pack_start(self.body, True, True, 0)

        # 1) Tek Satır LGS Geri Sayım Kartı
        lgs_card = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        lgs_card.get_style_context().add_class("card")
        self.body.pack_start(lgs_card, False, False, 0)

        lgs_left = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=1)
        lgs_card.pack_start(lgs_left, True, True, 0)
        lgs_cap = Gtk.Label(label="LGS")
        lgs_cap.get_style_context().add_class("muted-cap")
        lgs_cap.set_xalign(0)
        lgs_left.pack_start(lgs_cap, False, False, 0)

        self.lgs_days_lbl = Gtk.Label(label="-- GÜN")
        self.lgs_days_lbl.get_style_context().add_class("lgs-days")
        self.lgs_days_lbl.set_xalign(0)
        lgs_left.pack_start(self.lgs_days_lbl, False, False, 0)

        lgs_right = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=1)
        lgs_card.pack_end(lgs_right, False, False, 0)
        self.lgs_hms_lbl = Gtk.Label(label="--:--:--")
        self.lgs_hms_lbl.get_style_context().add_class("lgs-hms")
        self.lgs_hms_lbl.set_xalign(1)
        lgs_right.pack_start(self.lgs_hms_lbl, False, False, 0)

        self.lgs_target_lbl = Gtk.Label(label=self.cfg.get("lgs_tarihi", "2027-06-06 09:30"))
        self.lgs_target_lbl.get_style_context().add_class("lgs-target")
        self.lgs_target_lbl.set_xalign(1)
        lgs_right.pack_start(self.lgs_target_lbl, False, False, 0)

        # 2) Ders Programı Kartı
        sched_card = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        sched_card.get_style_context().add_class("card")
        self.body.pack_start(sched_card, False, False, 0)

        self.status_bar = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        self.status_bar.get_style_context().add_class("status-bar")
        sched_card.pack_start(self.status_bar, False, False, 0)

        self.status_dot = Gtk.Label(label="●")
        self.status_dot.get_style_context().add_class("status-dot")
        self.status_bar.pack_start(self.status_dot, False, False, 0)

        self.status_txt = Gtk.Label(label="Hesaplanıyor…")
        self.status_txt.get_style_context().add_class("status-txt")
        self.status_txt.set_xalign(0)
        self.status_bar.pack_start(self.status_txt, True, True, 0)

        self.status_rem = Gtk.Label(label="")
        self.status_rem.get_style_context().add_class("status-rem")
        self.status_bar.pack_end(self.status_rem, False, False, 0)

        # Gün sekmeleri (Pzt–Cum)
        tab_strip = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=2)
        tab_strip.set_homogeneous(True)
        tab_strip.get_style_context().add_class("tab-strip")
        sched_card.pack_start(tab_strip, False, False, 0)

        for idx, name in enumerate(GUN_KISA):
            btn = Gtk.Button(label=name)
            btn.get_style_context().add_class("day-tab")
            if idx == self.selected_day:
                btn.get_style_context().add_class("day-tab-active")
            btn.connect("clicked", self._on_day_selected, idx)
            tab_strip.pack_start(btn, True, True, 0)
            self.day_buttons.append(btn)

        self.lessons_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2)
        sched_card.pack_start(self.lessons_box, False, False, 0)

        # 3) Formül + Motivasyon Kartı
        study_card = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=5)
        study_card.get_style_context().add_class("card")
        self.body.pack_start(study_card, False, False, 0)

        f_top = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        study_card.pack_start(f_top, False, False, 0)
        self.formula_subj_lbl = Gtk.Label(label="")
        self.formula_subj_lbl.get_style_context().add_class("formula-subj")
        self.formula_subj_lbl.set_xalign(0)
        f_top.pack_start(self.formula_subj_lbl, True, True, 0)

        f_btn = Gtk.Button(label="↻")
        f_btn.get_style_context().add_class("swap-btn")
        f_btn.connect("clicked", self._next_formula)
        f_top.pack_end(f_btn, False, False, 0)

        self.formula_txt_lbl = Gtk.Label(label="")
        self.formula_txt_lbl.get_style_context().add_class("formula-txt")
        self.formula_txt_lbl.set_xalign(0)
        self.formula_txt_lbl.set_line_wrap(True)
        self.formula_txt_lbl.set_max_width_chars(38)
        study_card.pack_start(self.formula_txt_lbl, False, False, 0)

        sep = Gtk.Box()
        sep.get_style_context().add_class("sep-line")
        study_card.pack_start(sep, False, False, 2)

        q_top = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        study_card.pack_start(q_top, False, False, 0)
        q_cap = Gtk.Label(label="MOTİVASYON")
        q_cap.get_style_context().add_class("muted-cap")
        q_cap.set_xalign(0)
        q_top.pack_start(q_cap, True, True, 0)

        q_btn = Gtk.Button(label="↻")
        q_btn.get_style_context().add_class("swap-btn")
        q_btn.connect("clicked", self._next_quote)
        q_top.pack_end(q_btn, False, False, 0)

        self.quote_lbl = Gtk.Label(label="")
        self.quote_lbl.get_style_context().add_class("quote-txt")
        self.quote_lbl.set_xalign(0)
        self.quote_lbl.set_line_wrap(True)
        self.quote_lbl.set_max_width_chars(40)
        study_card.pack_start(self.quote_lbl, False, False, 0)

        self.show_all()
        self.mini_box.hide()

    def _on_drag(self, _widget, event):
        if event.button == 1:
            self.begin_move_drag(event.button, int(event.x_root), int(event.y_root), event.time)

    def _on_day_selected(self, _btn, idx):
        if idx == self.selected_day:
            return
        self.selected_day = idx
        for i, b in enumerate(self.day_buttons):
            ctx = b.get_style_context()
            if i == idx:
                ctx.add_class("day-tab-active")
            else:
                ctx.remove_class("day-tab-active")
        self._render_schedule()

    def _toggle_pin(self, _btn):
        self.always_on_top = not self.always_on_top
        self.set_keep_above(self.always_on_top)
        btn_ctx = self.pin_btn.get_style_context()
        sh_ctx = self.shell.get_style_context()
        if self.always_on_top:
            btn_ctx.add_class("hdr-btn-active")
            sh_ctx.add_class("shell-pinned")
        else:
            btn_ctx.remove_class("hdr-btn-active")
            sh_ctx.remove_class("shell-pinned")
        self.cfg["ustte_tut"] = self.always_on_top
        save_config(self.cfg)

    def _toggle_mini(self, _btn):
        self.is_mini = not self.is_mini
        if self.is_mini:
            self.body.hide()
            self.mini_box.show()
            self.mini_btn.set_label("▢")
            self.resize(300, 60)
        else:
            self.mini_box.hide()
            self.body.show()
            self.mini_btn.set_label("—")
            self.resize(320, 100)

    def _next_formula(self, _btn):
        items = self.cfg.get("formuller", [])
        if items:
            self.formula_idx = (self.formula_idx + 1) % len(items)
            self._refresh_formula()

    def _refresh_formula(self):
        items = self.cfg.get("formuller", [])
        if items:
            subj, txt = items[self.formula_idx % len(items)]
            self.formula_subj_lbl.set_label(subj)
            self.formula_txt_lbl.set_label(txt)

    def _next_quote(self, _btn):
        quotes = self.cfg.get("motivasyonlar", [])
        if len(quotes) > 1:
            choices = [i for i in range(len(quotes)) if i != self.quote_idx]
            self.quote_idx = random.choice(choices)
            self._refresh_quote()

    def _refresh_quote(self):
        quotes = self.cfg.get("motivasyonlar", [])
        if quotes:
            self.quote_lbl.set_label(f"“{quotes[self.quote_idx % len(quotes)]}”")

    def _get_live_status(self, now: datetime):
        wd = now.weekday()
        if wd >= 5:
            return False, -1, "Hafta sonu · Tekrar günü", "", "Hafta sonu", -1
        bells = self.cfg["ders_saatleri_cuma"] if wd == 4 else self.cfg["ders_saatleri_haftaici"]
        lessons = self.cfg["ders_programi"][wd]
        now_min = now.hour * 60 + now.minute

        def to_m(hhmm):
            h, m = map(int, hhmm.split(":"))
            return h * 60 + m

        for i, (ders, _ogrt) in enumerate(lessons):
            b = to_m(bells[i]["baslangic"])
            e = to_m(bells[i]["bitis"])
            if b <= now_min < e:
                rem = e - now_min
                return True, i, f"{i+1}. Ders · {ders}", f"{rem} dk", f"{ders} ({rem} dk)", wd
            if now_min < b:
                rem = b - now_min
                if i == 0:
                    return False, -1, f"İlk ders: {ders}", f"{rem} dk", f"1. derse {rem} dk", wd
                prev_e = to_m(bells[i - 1]["bitis"])
                ara = "Öğle Arası" if (b - prev_e) >= 35 else "Teneffüs"
                return False, -1, f"{ara} · {ders}", f"{rem} dk", f"{ara} ({rem} dk)", wd

        return False, -1, "Dersler tamamlandı", "", "Dersler bitti", wd

    def _render_schedule(self):
        now = datetime.now()
        in_lesson, active_idx, text, rem, mini_txt, today_wd = self._get_live_status(now)
        self._mini_sched = mini_txt

        for widget, cls in (
            (self.status_bar, "status-bar-live"),
            (self.status_dot, "status-dot-live"),
            (self.status_txt, "status-txt-live"),
        ):
            ctx = widget.get_style_context()
            if in_lesson:
                ctx.add_class(cls)
            else:
                ctx.remove_class(cls)

        self.status_txt.set_label(text)
        self.status_rem.set_label(rem)

        for child in self.lessons_box.get_children():
            self.lessons_box.remove(child)

        day_idx = self.selected_day
        bells = self.cfg["ders_saatleri_cuma"] if day_idx == 4 else self.cfg["ders_saatleri_haftaici"]
        lessons = self.cfg["ders_programi"][day_idx]

        for i, (ders, ogrt) in enumerate(lessons):
            is_act = (today_wd == day_idx and active_idx == i)
            row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
            row.get_style_context().add_class("lesson-row")
            if is_act:
                row.get_style_context().add_class("lesson-row-active")

            lbl_idx = Gtk.Label(label=f"{i+1}")
            lbl_idx.set_width_chars(2)
            lbl_idx.get_style_context().add_class("l-idx")
            if is_act:
                lbl_idx.get_style_context().add_class("l-idx-active")
            row.pack_start(lbl_idx, False, False, 0)

            lbl_time = Gtk.Label(label=bells[i]["baslangic"])
            lbl_time.set_width_chars(5)
            lbl_time.set_xalign(0)
            lbl_time.get_style_context().add_class("l-time")
            if is_act:
                lbl_time.get_style_context().add_class("l-time-active")
            row.pack_start(lbl_time, False, False, 0)

            lbl_name = Gtk.Label(label=ders)
            lbl_name.set_xalign(0)
            lbl_name.get_style_context().add_class("l-name")
            if is_act:
                lbl_name.get_style_context().add_class("l-name-active")
            row.pack_start(lbl_name, True, True, 0)

            short_ogrt = ogrt if len(ogrt) <= 7 else ogrt[:6] + "."
            lbl_t = Gtk.Label(label=short_ogrt)
            lbl_t.set_xalign(1)
            lbl_t.get_style_context().add_class("l-teacher")
            if is_act:
                lbl_t.get_style_context().add_class("l-teacher-active")
            row.pack_end(lbl_t, False, False, 0)

            self.lessons_box.pack_start(row, False, False, 0)

        self.lessons_box.show_all()

    def _open_settings(self, _btn):
        dialog = Gtk.Dialog(title="Widget Ayarları", transient_for=self, flags=0)
        dialog.add_buttons("Vazgeç", Gtk.ResponseType.CANCEL, "Kaydet", Gtk.ResponseType.OK)
        dialog.set_default_size(460, 420)

        area = dialog.get_content_area()
        area.set_border_width(10)

        notebook = Gtk.Notebook()
        area.pack_start(notebook, True, True, 0)

        # --- Sekme 1: Genel ---
        gen_grid = Gtk.Grid(column_spacing=10, row_spacing=10)
        gen_grid.set_border_width(12)
        e_sinif = Gtk.Entry()
        e_sinif.set_text(self.cfg.get("sinif_adi", "8/A"))
        e_okul = Gtk.Entry()
        e_okul.set_text(self.cfg.get("okul_adi", "8. Sınıf LGS"))
        e_lgs = Gtk.Entry()
        e_lgs.set_text(self.cfg.get("lgs_tarihi", "2027-06-06 09:30"))

        for r, (lbl_txt, entry) in enumerate([("Sınıf Adı:", e_sinif), ("Okul / Başlık:", e_okul), ("LGS Tarihi:", e_lgs)]):
            lbl = Gtk.Label(label=lbl_txt)
            lbl.set_xalign(0)
            entry.set_hexpand(True)
            gen_grid.attach(lbl, 0, r, 1, 1)
            gen_grid.attach(entry, 1, r, 1, 1)

        hint = Gtk.Label(label="Tarih biçimi: YYYY-AA-GG SS:DD  (örn. 2027-06-06 09:30)")
        hint.set_xalign(0)
        gen_grid.attach(hint, 1, 3, 1, 1)
        notebook.append_page(gen_grid, Gtk.Label(label="Genel"))

        # --- Sekme 2: Ders Programı ---
        sched_draft = json.loads(json.dumps(self.cfg.get("ders_programi", DEFAULT_CONFIG["ders_programi"])))
        prog_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        prog_box.set_border_width(10)

        day_combo = Gtk.ComboBoxText()
        for g_name in ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma"]:
            day_combo.append_text(g_name)
        day_combo.set_active(self.selected_day)
        prog_box.pack_start(day_combo, False, False, 0)

        prog_grid = Gtk.Grid(column_spacing=8, row_spacing=6)
        prog_box.pack_start(prog_grid, True, True, 0)

        for c, h_txt in enumerate(["#", "Ders Adı", "Öğretmen (İsteğe bağlı)"]):
            hl = Gtk.Label(label=h_txt)
            hl.set_xalign(0)
            prog_grid.attach(hl, c, 0, 1, 1)

        lesson_entries = []
        for i in range(7):
            num_l = Gtk.Label(label=f"{i+1}.")
            e_ders = Gtk.Entry()
            e_ders.set_hexpand(True)
            e_ogrt = Gtk.Entry()
            e_ogrt.set_width_chars(12)
            prog_grid.attach(num_l, 0, i + 1, 1, 1)
            prog_grid.attach(e_ders, 1, i + 1, 1, 1)
            prog_grid.attach(e_ogrt, 2, i + 1, 1, 1)
            lesson_entries.append((e_ders, e_ogrt))

        active_edit_day = [self.selected_day]

        def load_day_fields(d_idx):
            for i in range(7):
                ders, ogrt = sched_draft[d_idx][i]
                lesson_entries[i][0].set_text(ders)
                lesson_entries[i][1].set_text(ogrt)

        def save_day_fields(d_idx):
            for i in range(7):
                sched_draft[d_idx][i] = [
                    lesson_entries[i][0].get_text().strip() or "Boş Ders",
                    lesson_entries[i][1].get_text().strip(),
                ]

        def on_day_combo_changed(combo):
            save_day_fields(active_edit_day[0])
            new_idx = combo.get_active()
            if 0 <= new_idx < 5:
                active_edit_day[0] = new_idx
                load_day_fields(new_idx)

        load_day_fields(active_edit_day[0])
        day_combo.connect("changed", on_day_combo_changed)
        notebook.append_page(prog_box, Gtk.Label(label="Ders Programı"))

        # --- Sekme 3: Zil Saatleri ---
        bell_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        bell_box.set_border_width(10)

        bell_combo = Gtk.ComboBoxText()
        bell_combo.append_text("Pazartesi – Perşembe Zil Saatleri")
        bell_combo.append_text("Cuma Özel Zil Saatleri")
        bell_combo.set_active(0)
        bell_box.pack_start(bell_combo, False, False, 0)

        bell_draft = {
            0: json.loads(json.dumps(self.cfg.get("ders_saatleri_haftaici", DEFAULT_CONFIG["ders_saatleri_haftaici"]))),
            1: json.loads(json.dumps(self.cfg.get("ders_saatleri_cuma", DEFAULT_CONFIG["ders_saatleri_cuma"]))),
        }

        bell_grid = Gtk.Grid(column_spacing=8, row_spacing=6)
        bell_box.pack_start(bell_grid, True, True, 0)
        for c, h_txt in enumerate(["Ders", "Başlangıç (SS:DD)", "Bitiş (SS:DD)"]):
            hl = Gtk.Label(label=h_txt)
            hl.set_xalign(0)
            bell_grid.attach(hl, c, 0, 1, 1)

        bell_entries = []
        for i in range(7):
            bell_grid.attach(Gtk.Label(label=f"{i+1}. Ders"), 0, i + 1, 1, 1)
            eb = Gtk.Entry()
            ee = Gtk.Entry()
            eb.set_width_chars(8)
            ee.set_width_chars(8)
            bell_grid.attach(eb, 1, i + 1, 1, 1)
            bell_grid.attach(ee, 2, i + 1, 1, 1)
            bell_entries.append((eb, ee))

        active_bell_mode = [0]

        def load_bell_fields(mode):
            for i in range(7):
                bell_entries[i][0].set_text(bell_draft[mode][i]["baslangic"])
                bell_entries[i][1].set_text(bell_draft[mode][i]["bitis"])

        def save_bell_fields(mode):
            for i in range(7):
                b_txt = bell_entries[i][0].get_text().strip()
                e_txt = bell_entries[i][1].get_text().strip()
                try:
                    datetime.strptime(b_txt, "%H:%M")
                    datetime.strptime(e_txt, "%H:%M")
                    bell_draft[mode][i] = {"baslangic": b_txt, "bitis": e_txt}
                except ValueError:
                    pass

        def on_bell_combo_changed(combo):
            save_bell_fields(active_bell_mode[0])
            new_m = combo.get_active()
            if new_m in (0, 1):
                active_bell_mode[0] = new_m
                load_bell_fields(new_m)

        load_bell_fields(0)
        bell_combo.connect("changed", on_bell_combo_changed)
        notebook.append_page(bell_box, Gtk.Label(label="Zil Saatleri"))

        dialog.show_all()
        if dialog.run() == Gtk.ResponseType.OK:
            save_day_fields(active_edit_day[0])
            save_bell_fields(active_bell_mode[0])

            new_date = e_lgs.get_text().strip()
            try:
                datetime.strptime(new_date, "%Y-%m-%d %H:%M")
                self.cfg["lgs_tarihi"] = new_date
            except ValueError:
                pass
            self.cfg["sinif_adi"] = e_sinif.get_text().strip() or "8/A"
            self.cfg["okul_adi"] = e_okul.get_text().strip() or "8. Sınıf LGS"
            self.cfg["ders_programi"] = sched_draft
            self.cfg["ders_saatleri_haftaici"] = bell_draft[0]
            self.cfg["ders_saatleri_cuma"] = bell_draft[1]
            save_config(self.cfg)

            self.badge_lbl.set_label(self.cfg["sinif_adi"])
            self.title_lbl.set_label(self._short_title(self.cfg["okul_adi"]))
            self.lgs_target_lbl.set_label(self.cfg["lgs_tarihi"])
            self._render_schedule()
        dialog.destroy()

    def _tick(self):
        now = datetime.now()
        self.clock_lbl.set_label(now.strftime("%H:%M"))

        try:
            target = datetime.strptime(self.cfg.get("lgs_tarihi", "2027-06-06 09:30"), "%Y-%m-%d %H:%M")
        except ValueError:
            target = now + timedelta(days=180)

        diff = target - now
        if diff.total_seconds() > 0:
            days = diff.days
            hours, rem = divmod(diff.seconds, 3600)
            minutes, secs = divmod(rem, 60)
            self.lgs_days_lbl.set_label(f"{days} GÜN")
            self.lgs_hms_lbl.set_label(f"{hours:02d}:{minutes:02d}:{secs:02d}")
            self.mini_lgs_lbl.set_label(f"LGS {days}g")
        else:
            self.lgs_days_lbl.set_label("LGS GÜNÜ")
            self.lgs_hms_lbl.set_label("00:00:00")
            self.mini_lgs_lbl.set_label("LGS Günü")

        if self._last_sched_min != now.minute:
            self._last_sched_min = now.minute
            self._render_schedule()

        self.mini_sched_lbl.set_label(self._mini_sched)
        return True


def main():
    win = PardusLGSWidget()
    win.connect("destroy", Gtk.main_quit)
    Gtk.main()


if __name__ == "__main__":
    main()