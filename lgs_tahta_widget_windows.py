#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
8. Sınıf LGS Masaüstü Widget'ı — 8. Sınıf LGS (Kompakt Windows Native Sürüm)
Tarayıcı gerektirmez; doğrudan Windows masaüstünde yüzen küçük, şık widget olarak çalışır.
Ek paket kurulumu gerektirmez (Python ile gelen hazır tkinter kullanır).
"""

import ctypes
import json
import random
import tkinter as tk
from datetime import datetime, timedelta
from pathlib import Path
from tkinter import messagebox, ttk

# Windows Yüksek DPI netlik ayarı (kesilme ve bulanıklığı önler)
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
except Exception:
    try:
        ctypes.windll.user32.SetProcessDPIAware()
    except Exception:
        pass

APP_DIR = Path(__file__).resolve().parent
CONFIG_PATH = APP_DIR / "ayarlar.json"

CHROMA = "#010203"

# Obsidian / Zinc palet
BG_SHELL = "#111114"
BG_CARD = "#18181b"
BG_ELEVATED = "#222227"
BG_HOVER = "#2a2a31"
BG_PRESS = "#0e0e11"
BORDER = "#27272a"
BORDER_ACTIVE = "#3f3f46"

TEXT_PRIMARY = "#fafafa"
TEXT_SECONDARY = "#a1a1aa"
TEXT_MUTED = "#71717a"

AMBER = "#f59e0b"
AMBER_BG = "#261c0c"
EMERALD = "#10b981"
EMERALD_BG = "#0d261e"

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


def draw_rounded_rect(canvas: tk.Canvas, x1, y1, x2, y2, r, **kwargs):
    points = [
        x1 + r, y1,
        x2 - r, y1,
        x2, y1,
        x2, y1 + r,
        x2, y2 - r,
        x2, y2,
        x2 - r, y2,
        x1 + r, y2,
        x1, y2,
        x1, y2 - r,
        x1, y1 + r,
        x1, y1,
    ]
    return canvas.create_polygon(points, smooth=True, splinesteps=24, **kwargs)


class TactileButton(tk.Label):
    def __init__(
        self,
        parent,
        text,
        command,
        bg=BG_ELEVATED,
        fg=TEXT_SECONDARY,
        hover_bg=BG_HOVER,
        active_bg=BG_PRESS,
        font=("Segoe UI", 8, "bold"),
        padx=7,
        pady=3,
        border_color=BORDER,
    ):
        super().__init__(
            parent,
            text=text,
            bg=bg,
            fg=fg,
            font=font,
            padx=padx,
            pady=pady,
            cursor="hand2",
            highlightthickness=1,
            highlightbackground=border_color,
        )
        self._cmd = command
        self._bg = bg
        self._fg = fg
        self._hover_bg = hover_bg
        self._active_bg = active_bg
        self._border = border_color

        self.bind("<Enter>", self._on_enter)
        self.bind("<Leave>", self._on_leave)
        self.bind("<ButtonPress-1>", self._on_press)
        self.bind("<ButtonRelease-1>", self._on_release)

    def set_palette(self, bg, fg, hover_bg=None, border_color=None):
        self._bg = bg
        self._fg = fg
        if hover_bg is not None:
            self._hover_bg = hover_bg
        if border_color is not None:
            self._border = border_color
        self.configure(bg=self._bg, fg=self._fg, highlightbackground=self._border)

    def _on_enter(self, _e):
        self.configure(bg=self._hover_bg)

    def _on_leave(self, _e):
        self.configure(bg=self._bg)

    def _on_press(self, _e):
        self.configure(bg=self._active_bg)

    def _on_release(self, e):
        self.configure(bg=self._hover_bg)
        if 0 <= e.x <= self.winfo_width() and 0 <= e.y <= self.winfo_height():
            self._cmd()


class DesktopLGSWidget:
    MIN_WIDTH = 310

    def __init__(self, root: tk.Tk):
        self.root = root
        self.cfg = load_config()
        self.is_mini = False
        self.always_on_top = bool(self.cfg.get("ustte_tut", False))

        self._drag_x = 0
        self._drag_y = 0
        self._last_size = (0, 0)

        today_wd = datetime.now().weekday()
        self.selected_day = today_wd if today_wd < 5 else 0
        self._pill_current_x = float(self.selected_day)
        self._pill_anim_job = None
        self.tab_w = 276
        self.tab_h = 22

        doy = datetime.now().timetuple().tm_yday
        self.formula_idx = doy % max(1, len(self.cfg["formuller"]))
        self.quote_idx = doy % max(1, len(self.cfg["motivasyonlar"]))
        self._last_sched_min = None
        self._mini_sched = ""

        self.root.title("8. Sınıf LGS Widget")
        self.root.overrideredirect(True)
        self.root.configure(bg=CHROMA)
        self.root.attributes("-topmost", self.always_on_top)
        try:
            self.root.wm_attributes("-transparentcolor", CHROMA)
        except tk.TclError:
            self.root.configure(bg=BG_SHELL)

        self._build_shell()
        self._render_schedule()
        self._refresh_formula()
        self._refresh_quote()
        self._tick()
        self.root.update_idletasks()
        self._sync_shell_shape()
        self._position_top_right()

    def _position_top_right(self):
        self.root.update_idletasks()
        sw = self.root.winfo_screenwidth()
        w = max(self.MIN_WIDTH, self.bg_canvas.winfo_reqwidth())
        x = max(14, sw - w - 20)
        y = 20
        self.root.geometry(f"+{x}+{y}")

    def _build_shell(self):
        self.bg_canvas = tk.Canvas(
            self.root,
            width=self.MIN_WIDTH + 16,
            height=360,
            bg=CHROMA,
            highlightthickness=0,
            bd=0,
        )
        self.bg_canvas.pack(fill="both", expand=True)

        self.content = tk.Frame(self.bg_canvas, bg=BG_SHELL)
        self.win_item = self.bg_canvas.create_window(8, 8, anchor="nw", window=self.content)
        self.content.bind("<Configure>", self._sync_shell_shape)

        # --- Sürüklenebilir Kompakt Başlık ---
        self.header = tk.Frame(self.content, bg=BG_SHELL, pady=2)
        self.header.pack(fill="x", padx=4)
        self._bind_drag(self.header)

        self.badge_lbl = tk.Label(
            self.header,
            text=self.cfg.get("sinif_adi", "8/A"),
            bg=AMBER_BG,
            fg=AMBER,
            font=("Segoe UI", 8, "bold"),
            padx=5,
            pady=1,
            highlightthickness=1,
            highlightbackground="#5c4012",
        )
        self.badge_lbl.pack(side="left")
        self._bind_drag(self.badge_lbl)

        self.title_lbl = tk.Label(
            self.header,
            text=self._short_title(self.cfg.get("okul_adi", "8. Sınıf LGS")),
            bg=BG_SHELL,
            fg=TEXT_PRIMARY,
            font=("Segoe UI", 9, "bold"),
            padx=6,
        )
        self.title_lbl.pack(side="left")
        self._bind_drag(self.title_lbl)

        TactileButton(
            self.header, "✕", self.root.destroy, bg=BG_SHELL, fg=TEXT_MUTED, hover_bg="#3b1518", border_color=BG_SHELL, padx=4, pady=1
        ).pack(side="right")

        TactileButton(
            self.header, "⚙", self._open_settings, bg=BG_SHELL, fg=TEXT_MUTED, hover_bg=BG_ELEVATED, border_color=BG_SHELL, padx=4, pady=1
        ).pack(side="right", padx=1)

        self.mini_btn = TactileButton(
            self.header, "—", self._toggle_mini, bg=BG_SHELL, fg=TEXT_MUTED, hover_bg=BG_ELEVATED, border_color=BG_SHELL, padx=4, pady=1
        )
        self.mini_btn.pack(side="right", padx=1)

        self.pin_btn = TactileButton(
            self.header,
            "Üst",
            self._toggle_pin,
            bg=AMBER_BG if self.always_on_top else BG_SHELL,
            fg=AMBER if self.always_on_top else TEXT_MUTED,
            hover_bg=BG_ELEVATED,
            border_color="#5c4012" if self.always_on_top else BG_SHELL,
            font=("Segoe UI", 7, "bold"),
            padx=4,
            pady=1,
        )
        self.pin_btn.pack(side="right", padx=1)

        self.clock_lbl = tk.Label(
            self.header, text="00:00", bg=BG_SHELL, fg=TEXT_SECONDARY, font=("Consolas", 9, "bold"), padx=3
        )
        self.clock_lbl.pack(side="right")
        self._bind_drag(self.clock_lbl)

        # --- Mini Hap Modu ---
        self.mini_frame = tk.Frame(self.content, bg=BG_SHELL, padx=5, pady=3)
        self.mini_lgs_lbl = tk.Label(self.mini_frame, text="LGS --g", bg=BG_SHELL, fg=AMBER, font=("Consolas", 9, "bold"))
        self.mini_lgs_lbl.pack(side="left")
        tk.Label(self.mini_frame, text=" · ", bg=BG_SHELL, fg=TEXT_MUTED, font=("Segoe UI", 9)).pack(side="left")
        self.mini_sched_lbl = tk.Label(self.mini_frame, text="Yükleniyor", bg=BG_SHELL, fg=TEXT_PRIMARY, font=("Segoe UI", 8, "bold"))
        self.mini_sched_lbl.pack(side="left")
        for w in (self.mini_frame, self.mini_lgs_lbl, self.mini_sched_lbl):
            self._bind_drag(w)

        # --- Ana Gövde ---
        self.body = tk.Frame(self.content, bg=BG_SHELL, padx=3, pady=3)
        self.body.pack(fill="both", expand=True)

        # 1) Tek Satır Kompakt LGS Geri Sayım Kartı
        lgs_card = self._make_card(self.body, bottom_pad=5)
        lgs_row = tk.Frame(lgs_card, bg=BG_CARD)
        lgs_row.pack(fill="x")

        left_lgs = tk.Frame(lgs_row, bg=BG_CARD)
        left_lgs.pack(side="left")
        tk.Label(left_lgs, text="LGS", bg=BG_CARD, fg=TEXT_MUTED, font=("Segoe UI", 7, "bold")).pack(anchor="w")
        self.lgs_days_lbl = tk.Label(left_lgs, text="-- GÜN", bg=BG_CARD, fg=AMBER, font=("Consolas", 13, "bold"))
        self.lgs_days_lbl.pack(anchor="w")

        right_lgs = tk.Frame(lgs_row, bg=BG_CARD)
        right_lgs.pack(side="right", padx=(12, 0))
        self.lgs_hms_lbl = tk.Label(right_lgs, text="--:--:--", bg=BG_CARD, fg=TEXT_PRIMARY, font=("Consolas", 12, "bold"))
        self.lgs_hms_lbl.pack(anchor="e")
        self.lgs_target_lbl = tk.Label(
            right_lgs, text=self.cfg.get("lgs_tarihi", "2027-06-06 09:30"), bg=BG_CARD, fg=TEXT_MUTED, font=("Consolas", 7)
        )
        self.lgs_target_lbl.pack(anchor="e")

        # 2) Kompakt Ders Programı Kartı
        sched_card = self._make_card(self.body, bottom_pad=5)
        self.status_bar = tk.Frame(sched_card, bg=BG_SHELL, highlightthickness=1, highlightbackground=BORDER, padx=6, pady=3)
        self.status_bar.pack(fill="x", pady=(0, 5))
        self.status_dot = tk.Label(self.status_bar, text="●", bg=BG_SHELL, fg=TEXT_MUTED, font=("Segoe UI", 7))
        self.status_dot.pack(side="left", padx=(0, 4))
        self.status_text_lbl = tk.Label(
            self.status_bar, text="Hesaplanıyor…", bg=BG_SHELL, fg=TEXT_SECONDARY, font=("Segoe UI", 8, "bold"), anchor="w"
        )
        self.status_text_lbl.pack(side="left", fill="x", expand=True)
        self.status_rem_lbl = tk.Label(self.status_bar, text="", bg=BG_SHELL, fg=TEXT_PRIMARY, font=("Consolas", 8, "bold"))
        self.status_rem_lbl.pack(side="right")

        self.tab_canvas = tk.Canvas(
            sched_card, width=self.tab_w, height=self.tab_h, bg=BG_SHELL, highlightthickness=1, highlightbackground=BORDER, bd=0
        )
        self.tab_canvas.pack(fill="x", pady=(0, 4))
        self.tab_canvas.bind("<Button-1>", self._on_tab_click)
        self.tab_canvas.bind("<Configure>", self._on_tab_resize)

        self.lessons_box = tk.Frame(sched_card, bg=BG_CARD)
        self.lessons_box.pack(fill="x")

        # 3) Kompakt Formül + Motivasyon Kartı
        study_card = self._make_card(self.body, bottom_pad=0)
        f_top = tk.Frame(study_card, bg=BG_CARD)
        f_top.pack(fill="x")
        self.formula_subj_lbl = tk.Label(f_top, text="", bg=BG_CARD, fg=AMBER, font=("Segoe UI", 7, "bold"))
        self.formula_subj_lbl.pack(side="left")
        TactileButton(
            f_top, "↻", self._next_formula, bg=BG_SHELL, fg=TEXT_SECONDARY, hover_bg=BG_HOVER, font=("Segoe UI", 7, "bold"), padx=5, pady=0
        ).pack(side="right")

        self.formula_txt_lbl = tk.Label(
            study_card,
            text="",
            bg=BG_CARD,
            fg=TEXT_PRIMARY,
            font=("Consolas", 8, "bold"),
            anchor="w",
            justify="left",
            wraplength=275,
        )
        self.formula_txt_lbl.pack(fill="x", pady=(2, 5))

        tk.Frame(study_card, bg=BORDER, height=1).pack(fill="x", pady=(0, 5))

        q_top = tk.Frame(study_card, bg=BG_CARD)
        q_top.pack(fill="x")
        tk.Label(q_top, text="MOTİVASYON", bg=BG_CARD, fg=TEXT_MUTED, font=("Segoe UI", 7, "bold")).pack(side="left")
        TactileButton(
            q_top, "↻", self._next_quote, bg=BG_SHELL, fg=TEXT_SECONDARY, hover_bg=BG_HOVER, font=("Segoe UI", 7, "bold"), padx=5, pady=0
        ).pack(side="right")

        self.quote_lbl = tk.Label(
            study_card,
            text="",
            bg=BG_CARD,
            fg=TEXT_SECONDARY,
            font=("Segoe UI", 8, "italic"),
            anchor="w",
            justify="left",
            wraplength=275,
        )
        self.quote_lbl.pack(fill="x", pady=(2, 0))

    @staticmethod
    def _short_title(name: str) -> str:
        return name if len(name) <= 16 else name[:15].rstrip() + "…"

    def _make_card(self, parent, bottom_pad=5):
        card = tk.Frame(
            parent,
            bg=BG_CARD,
            padx=8,
            pady=6,
            highlightthickness=1,
            highlightbackground=BORDER,
        )
        card.pack(fill="x", pady=(0, bottom_pad))
        return card

    def _sync_shell_shape(self, _event=None):
        req_w = max(self.MIN_WIDTH, self.content.winfo_reqwidth())
        req_h = self.content.winfo_reqheight()
        w = req_w + 16
        h = req_h + 16

        if self._last_size == (w, h):
            return
        self._last_size = (w, h)

        self.bg_canvas.configure(width=w, height=h)
        self.bg_canvas.itemconfigure(self.win_item, width=req_w)
        self.bg_canvas.delete("shell_bg")
        radius = 16 if not self.is_mini else 18
        border_col = "#5c4012" if self.always_on_top else BORDER_ACTIVE
        draw_rounded_rect(
            self.bg_canvas, 2, 2, w - 2, h - 2, radius, fill=BG_SHELL, outline=border_col, width=1, tags="shell_bg"
        )
        self.bg_canvas.tag_lower("shell_bg")

        # Wraplength değerlerini güncel genişliğe uyarla
        wrap_w = max(240, req_w - 34)
        self.formula_txt_lbl.configure(wraplength=wrap_w)
        self.quote_lbl.configure(wraplength=wrap_w)

    def _on_tab_resize(self, event):
        if event.width > 40 and event.width != self.tab_w:
            self.tab_w = event.width
            self._draw_day_tabs(self._pill_current_x)

    def _bind_drag(self, widget):
        widget.bind("<ButtonPress-1>", self._start_drag)
        widget.bind("<B1-Motion>", self._do_drag)

    def _start_drag(self, event):
        self._drag_x = event.x_root - self.root.winfo_x()
        self._drag_y = event.y_root - self.root.winfo_y()

    def _do_drag(self, event):
        self.root.geometry(f"+{event.x_root - self._drag_x}+{event.y_root - self._drag_y}")

    def _draw_day_tabs(self, pos_float):
        self.tab_canvas.delete("all")
        seg_w = self.tab_w / 5.0
        px1 = pos_float * seg_w + 2
        px2 = px1 + seg_w - 4
        draw_rounded_rect(self.tab_canvas, px1, 2, px2, self.tab_h - 2, 5, fill=TEXT_PRIMARY, outline="")

        for i, name in enumerate(GUN_KISA):
            cx = i * seg_w + seg_w / 2.0
            is_sel = round(pos_float) == i
            self.tab_canvas.create_text(
                cx,
                self.tab_h / 2.0,
                text=name,
                fill="#09090b" if is_sel else TEXT_SECONDARY,
                font=("Segoe UI", 7, "bold"),
            )

    def _on_tab_click(self, event):
        seg_w = self.tab_w / 5.0
        idx = max(0, min(4, int(event.x // seg_w)))
        if idx != self.selected_day:
            self.selected_day = idx
            self._animate_pill_to(idx)
            self._render_schedule()

    def _animate_pill_to(self, target_idx):
        if self._pill_anim_job is not None:
            self.root.after_cancel(self._pill_anim_job)
        start_val = self._pill_current_x
        steps = 10

        def step(i):
            t = i / steps
            eased = 1 - (1 - t) ** 3
            self._pill_current_x = start_val + (target_idx - start_val) * eased
            self._draw_day_tabs(self._pill_current_x)
            if i < steps:
                self._pill_anim_job = self.root.after(16, lambda: step(i + 1))
            else:
                self._pill_current_x = float(target_idx)
                self._pill_anim_job = None

        step(1)

    def _toggle_pin(self):
        self.always_on_top = not self.always_on_top
        self.root.attributes("-topmost", self.always_on_top)
        self.pin_btn.set_palette(
            bg=AMBER_BG if self.always_on_top else BG_SHELL,
            fg=AMBER if self.always_on_top else TEXT_MUTED,
            border_color="#5c4012" if self.always_on_top else BG_SHELL,
        )
        self.cfg["ustte_tut"] = self.always_on_top
        save_config(self.cfg)
        self._last_size = (0, 0)
        self._sync_shell_shape()

    def _toggle_mini(self):
        self.is_mini = not self.is_mini
        if self.is_mini:
            self.body.pack_forget()
            self.mini_frame.pack(fill="x")
            self.mini_btn.configure(text="▢")
        else:
            self.mini_frame.pack_forget()
            self.body.pack(fill="both", expand=True)
            self.mini_btn.configure(text="—")
        self._last_size = (0, 0)
        self.root.after(15, self._sync_shell_shape)

    def _next_formula(self):
        items = self.cfg.get("formuller", [])
        if items:
            self.formula_idx = (self.formula_idx + 1) % len(items)
            self._refresh_formula()

    def _refresh_formula(self):
        items = self.cfg.get("formuller", [])
        if items:
            subj, txt = items[self.formula_idx % len(items)]
            self.formula_subj_lbl.configure(text=subj)
            self.formula_txt_lbl.configure(text=txt)

    def _next_quote(self):
        quotes = self.cfg.get("motivasyonlar", [])
        if len(quotes) > 1:
            choices = [i for i in range(len(quotes)) if i != self.quote_idx]
            self.quote_idx = random.choice(choices)
            self._refresh_quote()

    def _refresh_quote(self):
        quotes = self.cfg.get("motivasyonlar", [])
        if quotes:
            self.quote_lbl.configure(text=f"“{quotes[self.quote_idx % len(quotes)]}”")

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

        bar_bg = EMERALD_BG if in_lesson else BG_SHELL
        bar_bd = "#14532d" if in_lesson else BORDER
        self.status_bar.configure(bg=bar_bg, highlightbackground=bar_bd)
        self.status_dot.configure(bg=bar_bg, fg=EMERALD if in_lesson else TEXT_MUTED)
        self.status_text_lbl.configure(bg=bar_bg, fg="#d1fae5" if in_lesson else TEXT_SECONDARY, text=text)
        self.status_rem_lbl.configure(bg=bar_bg, fg=TEXT_PRIMARY, text=rem)

        day_idx = self.selected_day
        for child in self.lessons_box.winfo_children():
            child.destroy()

        bells = self.cfg["ders_saatleri_cuma"] if day_idx == 4 else self.cfg["ders_saatleri_haftaici"]
        lessons = self.cfg["ders_programi"][day_idx]

        for i, (ders, ogrt) in enumerate(lessons):
            is_act = (today_wd == day_idx and active_idx == i)
            r_bg = EMERALD_BG if is_act else BG_CARD
            row = tk.Frame(
                self.lessons_box,
                bg=r_bg,
                padx=4,
                pady=1,
                highlightthickness=1 if is_act else 0,
                highlightbackground="#14532d",
            )
            row.pack(fill="x", pady=0)

            tk.Label(
                row, text=f"{i+1}", bg=r_bg, fg=EMERALD if is_act else TEXT_MUTED, font=("Consolas", 7, "bold"), width=2
            ).pack(side="left")
            tk.Label(
                row,
                text=bells[i]["baslangic"],
                bg=r_bg,
                fg="#a7f3d0" if is_act else TEXT_MUTED,
                font=("Consolas", 7),
                width=6,
                anchor="w",
            ).pack(side="left")
            tk.Label(
                row,
                text=ders,
                bg=r_bg,
                fg=TEXT_PRIMARY,
                font=("Segoe UI", 8, "bold" if is_act else "normal"),
                anchor="w",
            ).pack(side="left", fill="x", expand=True)
            short_ogrt = ogrt if len(ogrt) <= 7 else ogrt[:6] + "."
            tk.Label(
                row, text=short_ogrt, bg=r_bg, fg="#a7f3d0" if is_act else TEXT_MUTED, font=("Consolas", 7), anchor="e"
            ).pack(side="right", padx=(6, 0))

    def _open_settings(self):
        win = tk.Toplevel(self.root)
        win.title("Widget Ayarları")
        win.configure(bg=BG_SHELL)
        win.attributes("-topmost", True)
        win.resizable(False, False)

        nb = ttk.Notebook(win)
        nb.pack(fill="both", expand=True, padx=10, pady=(10, 6))

        # --- Sekme 1: Genel ---
        tab_gen = tk.Frame(nb, bg=BG_SHELL, padx=14, pady=12)
        nb.add(tab_gen, text=" Genel ")

        def make_entry(parent, width=22):
            return tk.Entry(
                parent,
                width=width,
                bg=BG_CARD,
                fg=TEXT_PRIMARY,
                insertbackground=TEXT_PRIMARY,
                relief="flat",
                highlightthickness=1,
                highlightbackground=BORDER,
                font=("Segoe UI", 9),
            )

        tk.Label(tab_gen, text="Sınıf Adı:", bg=BG_SHELL, fg=TEXT_SECONDARY, font=("Segoe UI", 8, "bold")).grid(row=0, column=0, sticky="w", pady=4)
        e_sinif = make_entry(tab_gen)
        e_sinif.insert(0, self.cfg.get("sinif_adi", "8/A"))
        e_sinif.grid(row=0, column=1, padx=(8, 0), pady=4)

        tk.Label(tab_gen, text="Okul / Başlık:", bg=BG_SHELL, fg=TEXT_SECONDARY, font=("Segoe UI", 8, "bold")).grid(row=1, column=0, sticky="w", pady=4)
        e_okul = make_entry(tab_gen)
        e_okul.insert(0, self.cfg.get("okul_adi", "8. Sınıf LGS"))
        e_okul.grid(row=1, column=1, padx=(8, 0), pady=4)

        tk.Label(tab_gen, text="LGS Tarihi:", bg=BG_SHELL, fg=TEXT_SECONDARY, font=("Segoe UI", 8, "bold")).grid(row=2, column=0, sticky="w", pady=4)
        e_lgs = make_entry(tab_gen)
        e_lgs.insert(0, self.cfg.get("lgs_tarihi", "2027-06-06 09:30"))
        e_lgs.grid(row=2, column=1, padx=(8, 0), pady=4)

        tk.Label(tab_gen, text="Biçim: YYYY-AA-GG SS:DD", bg=BG_SHELL, fg=TEXT_MUTED, font=("Segoe UI", 7)).grid(
            row=3, column=1, sticky="w", padx=(8, 0), pady=(0, 4)
        )

        # --- Sekme 2: Ders Programı ---
        tab_prog = tk.Frame(nb, bg=BG_SHELL, padx=12, pady=10)
        nb.add(tab_prog, text=" Ders Programı ")

        sched_draft = json.loads(json.dumps(self.cfg.get("ders_programi", DEFAULT_CONFIG["ders_programi"])))
        day_names = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma"]
        day_var = tk.StringVar(value=day_names[self.selected_day])
        active_edit_day = [self.selected_day]

        day_cb = ttk.Combobox(tab_prog, textvariable=day_var, values=day_names, state="readonly", width=18)
        day_cb.grid(row=0, column=0, columnspan=3, sticky="w", pady=(0, 8))

        tk.Label(tab_prog, text="#", bg=BG_SHELL, fg=TEXT_MUTED, font=("Segoe UI", 8, "bold")).grid(row=1, column=0, sticky="w")
        tk.Label(tab_prog, text="Ders Adı", bg=BG_SHELL, fg=TEXT_MUTED, font=("Segoe UI", 8, "bold")).grid(row=1, column=1, sticky="w", padx=4)
        tk.Label(tab_prog, text="Öğretmen (Opsiyonel)", bg=BG_SHELL, fg=TEXT_MUTED, font=("Segoe UI", 8, "bold")).grid(row=1, column=2, sticky="w", padx=4)

        lesson_entries = []
        for i in range(7):
            tk.Label(tab_prog, text=f"{i+1}.", bg=BG_SHELL, fg=TEXT_SECONDARY, font=("Consolas", 8, "bold")).grid(row=i + 2, column=0, sticky="w", pady=2)
            ed = make_entry(tab_prog, width=20)
            eo = make_entry(tab_prog, width=12)
            ed.grid(row=i + 2, column=1, padx=4, pady=2)
            eo.grid(row=i + 2, column=2, padx=4, pady=2)
            lesson_entries.append((ed, eo))

        def load_day_fields(d_idx):
            for i in range(7):
                ders, ogrt = sched_draft[d_idx][i]
                lesson_entries[i][0].delete(0, "end")
                lesson_entries[i][0].insert(0, ders)
                lesson_entries[i][1].delete(0, "end")
                lesson_entries[i][1].insert(0, ogrt)

        def save_day_fields(d_idx):
            for i in range(7):
                sched_draft[d_idx][i] = [
                    lesson_entries[i][0].get().strip() or "Boş Ders",
                    lesson_entries[i][1].get().strip(),
                ]

        def on_day_change(_e):
            save_day_fields(active_edit_day[0])
            new_idx = day_names.index(day_var.get())
            active_edit_day[0] = new_idx
            load_day_fields(new_idx)

        load_day_fields(active_edit_day[0])
        day_cb.bind("<<ComboboxSelected>>", on_day_change)

        # --- Sekme 3: Zil Saatleri ---
        tab_bell = tk.Frame(nb, bg=BG_SHELL, padx=12, pady=10)
        nb.add(tab_bell, text=" Zil Saatleri ")

        bell_modes = ["Pazartesi – Perşembe", "Cuma (Özel Zil)"]
        bell_var = tk.StringVar(value=bell_modes[0])
        active_bell_mode = [0]
        bell_draft = {
            0: json.loads(json.dumps(self.cfg.get("ders_saatleri_haftaici", DEFAULT_CONFIG["ders_saatleri_haftaici"]))),
            1: json.loads(json.dumps(self.cfg.get("ders_saatleri_cuma", DEFAULT_CONFIG["ders_saatleri_cuma"]))),
        }

        bell_cb = ttk.Combobox(tab_bell, textvariable=bell_var, values=bell_modes, state="readonly", width=22)
        bell_cb.grid(row=0, column=0, columnspan=3, sticky="w", pady=(0, 8))

        tk.Label(tab_bell, text="Ders", bg=BG_SHELL, fg=TEXT_MUTED, font=("Segoe UI", 8, "bold")).grid(row=1, column=0, sticky="w")
        tk.Label(tab_bell, text="Başlangıç", bg=BG_SHELL, fg=TEXT_MUTED, font=("Segoe UI", 8, "bold")).grid(row=1, column=1, sticky="w", padx=6)
        tk.Label(tab_bell, text="Bitiş", bg=BG_SHELL, fg=TEXT_MUTED, font=("Segoe UI", 8, "bold")).grid(row=1, column=2, sticky="w", padx=6)

        bell_entries = []
        for i in range(7):
            tk.Label(tab_bell, text=f"{i+1}. Ders", bg=BG_SHELL, fg=TEXT_SECONDARY, font=("Segoe UI", 8, "bold")).grid(row=i + 2, column=0, sticky="w", pady=2)
            eb = make_entry(tab_bell, width=9)
            ee = make_entry(tab_bell, width=9)
            eb.grid(row=i + 2, column=1, padx=6, pady=2)
            ee.grid(row=i + 2, column=2, padx=6, pady=2)
            bell_entries.append((eb, ee))

        def load_bell_fields(mode):
            for i in range(7):
                bell_entries[i][0].delete(0, "end")
                bell_entries[i][0].insert(0, bell_draft[mode][i]["baslangic"])
                bell_entries[i][1].delete(0, "end")
                bell_entries[i][1].insert(0, bell_draft[mode][i]["bitis"])

        def save_bell_fields(mode):
            for i in range(7):
                b_txt = bell_entries[i][0].get().strip()
                e_txt = bell_entries[i][1].get().strip()
                try:
                    datetime.strptime(b_txt, "%H:%M")
                    datetime.strptime(e_txt, "%H:%M")
                    bell_draft[mode][i] = {"baslangic": b_txt, "bitis": e_txt}
                except ValueError:
                    return False
            return True

        def on_bell_change(_e):
            save_bell_fields(active_bell_mode[0])
            new_m = bell_modes.index(bell_var.get())
            active_bell_mode[0] = new_m
            load_bell_fields(new_m)

        load_bell_fields(0)
        bell_cb.bind("<<ComboboxSelected>>", on_bell_change)

        def kaydet():
            save_day_fields(active_edit_day[0])
            if not save_bell_fields(active_bell_mode[0]):
                messagebox.showerror("Hatalı Saat", "Zil saatlerini SS:DD (örn. 08:30) biçiminde girin.", parent=win)
                return
            new_date = e_lgs.get().strip()
            try:
                datetime.strptime(new_date, "%Y-%m-%d %H:%M")
            except ValueError:
                messagebox.showerror("Hatalı Tarih", "LGS tarihini YYYY-AA-GG SS:DD biçiminde girin.", parent=win)
                return

            self.cfg["sinif_adi"] = e_sinif.get().strip() or "8/A"
            self.cfg["okul_adi"] = e_okul.get().strip() or "8. Sınıf LGS"
            self.cfg["lgs_tarihi"] = new_date
            self.cfg["ders_programi"] = sched_draft
            self.cfg["ders_saatleri_haftaici"] = bell_draft[0]
            self.cfg["ders_saatleri_cuma"] = bell_draft[1]
            save_config(self.cfg)

            self.badge_lbl.configure(text=self.cfg["sinif_adi"])
            self.title_lbl.configure(text=self._short_title(self.cfg["okul_adi"]))
            self.lgs_target_lbl.configure(text=new_date)
            self._render_schedule()
            self._last_size = (0, 0)
            self._sync_shell_shape()
            win.destroy()

        btn_row = tk.Frame(win, bg=BG_SHELL, padx=10, pady=8)
        btn_row.pack(fill="x")
        TactileButton(btn_row, "Kaydet", kaydet, bg=TEXT_PRIMARY, fg="#09090b", hover_bg="#e4e4e7", border_color=TEXT_PRIMARY, padx=14, pady=4).pack(side="right")
        TactileButton(btn_row, "Vazgeç", win.destroy, padx=10, pady=4).pack(side="right", padx=(0, 6))

    def _tick(self):
        now = datetime.now()
        self.clock_lbl.configure(text=now.strftime("%H:%M"))

        try:
            target = datetime.strptime(self.cfg.get("lgs_tarihi", "2027-06-06 09:30"), "%Y-%m-%d %H:%M")
        except ValueError:
            target = now + timedelta(days=180)

        diff = target - now
        if diff.total_seconds() > 0:
            days = diff.days
            hours, rem = divmod(diff.seconds, 3600)
            minutes, secs = divmod(rem, 60)
            self.lgs_days_lbl.configure(text=f"{days} GÜN")
            self.lgs_hms_lbl.configure(text=f"{hours:02d}:{minutes:02d}:{secs:02d}")
            self.mini_lgs_lbl.configure(text=f"LGS {days}g")
        else:
            self.lgs_days_lbl.configure(text="LGS GÜNÜ")
            self.lgs_hms_lbl.configure(text="00:00:00")
            self.mini_lgs_lbl.configure(text="LGS Günü")

        if self._last_sched_min != now.minute:
            self._last_sched_min = now.minute
            self._render_schedule()

        self.mini_sched_lbl.configure(text=self._mini_sched)
        self.root.after(1000, self._tick)


def main():
    root = tk.Tk()
    DesktopLGSWidget(root)
    root.mainloop()


if __name__ == "__main__":
    main()
