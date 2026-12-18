#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Cute Canva-Style Pastel 6-Grid Rich Menu Generator (2500x1686) for PLB Astrology LINE OA.
Soft creamy pastel cards, kawaii typography, adorable 3D polar bear medallions, zero clutter.
Row 1 (TOP 3 Most Popular):
  1. ดูดวงรายวัน (Butter Peach)  2. สีเสื้อมงคล (Baby Lavender)  3. ขอเลขเด็ด (Matcha Mint)
Row 2 (Popular Extras):
  4. หมวดอื่น ๆ (Baby Sky)       5. เสี่ยงเซียมซี (Strawberry Pink) 6. แชร์ให้เพื่อน (Peach Sorbet)
"""

from PIL import Image, ImageDraw, ImageFont
import math
import os

WIDTH = 2500
HEIGHT = 1686
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FONT_BOLD_PATH = os.path.join(BASE_DIR, "Prompt-Bold.ttf")
FONT_MED_PATH = os.path.join(BASE_DIR, "Prompt-Medium.ttf")
ASSETS_DIR = os.path.join(BASE_DIR, "public", "rich_menu_assets")


def resolve_asset_path(filename: str) -> str:
    p1 = os.path.join(BASE_DIR, filename)
    if os.path.exists(p1):
        return p1
    p2 = os.path.join(ASSETS_DIR, filename)
    if os.path.exists(p2):
        return p2
    return ""


def draw_pastel_sparkle(draw, cx, cy, r, fill):
    """Draw a cute 4-point Canva sparkle sticker."""
    pts = [
        (cx, cy - r),
        (cx + r * 0.28, cy - r * 0.28),
        (cx + r, cy),
        (cx + r * 0.28, cy + r * 0.28),
        (cx, cy + r),
        (cx - r * 0.28, cy + r * 0.28),
        (cx - r, cy),
        (cx - r * 0.28, cy - r * 0.28),
    ]
    draw.polygon(pts, fill=fill)


def generate_pastel_canva_rich_menu(output_path="rich_menu.png"):
    # Soft warm creamy-blush Canva background
    img = Image.new("RGBA", (WIDTH, HEIGHT), (255, 249, 245, 255))
    draw = ImageDraw.Draw(img)

    if os.path.exists(FONT_BOLD_PATH):
        font_title = ImageFont.truetype(FONT_BOLD_PATH, 74)
        font_sub = ImageFont.truetype(FONT_MED_PATH, 34)
        font_pill = ImageFont.truetype(FONT_BOLD_PATH, 30)
        font_btn = ImageFont.truetype(FONT_BOLD_PATH, 33)
    else:
        font_title = ImageFont.truetype("C:/Windows/Fonts/tahomabd.ttf", 70)
        font_sub = ImageFont.truetype("C:/Windows/Fonts/tahoma.ttf", 32)
        font_pill = font_title
        font_btn = font_title

    TITLE_DARK = (61, 44, 78)      # Warm deep plum (soft & super legible!)
    SUB_MUTED = (112, 95, 130)     # Soft dusty lavender-plum

    cards = [
        # ROW 1 — TOP 3 MOST POPULAR (Dreamy Canva Pastels)
        {
            "rect": (34, 34, 816, 822),
            "bg": (255, 244, 217, 255),          # Soft Butter Cream
            "border": (252, 211, 77, 255),       # Honey Pastel
            "sparkle": (251, 191, 36, 170),
            "tag_text": "ยอดนิยม #1",
            "tag_bg": (255, 255, 255, 235),
            "tag_color": (180, 83, 9),
            "title": "ดูดวงรายวัน",
            "sub": "ภาพรวม • งาน • เงิน • รัก",
            "btn_text": "เปิดดูดวงวันนี้ ›",
            "btn_bg": (245, 158, 11, 255),       # Warm Honey Gold
            "btn_fg": (255, 255, 255),
            "asset": "card_1_summary.jpg"
        },
        {
            "rect": (850, 34, 1650, 822),
            "bg": (243, 236, 255, 255),          # Soft Baby Lavender
            "border": (196, 181, 253, 255),      # Lilac Pastel
            "sparkle": (167, 139, 250, 170),
            "tag_text": "ยอดนิยม #2",
            "tag_bg": (255, 255, 255, 235),
            "tag_color": (109, 40, 217),
            "title": "สีเสื้อมงคล",
            "sub": "เสริมงาน • เงิน • กาลกิณี",
            "btn_text": "เช็กสีเสื้อวันนี้ ›",
            "btn_bg": (139, 92, 246, 255),       # Soft Lavender Purple
            "btn_fg": (255, 255, 255),
            "asset": "bear_wardrobe.jpg"
        },
        {
            "rect": (1684, 34, 2466, 822),
            "bg": (226, 249, 239, 255),          # Soft Matcha Mint
            "border": (110, 231, 183, 255),      # Mint Pastel
            "sparkle": (52, 211, 153, 170),
            "tag_text": "ยอดนิยม #3",
            "tag_bg": (255, 255, 255, 235),
            "tag_color": (4, 120, 87),
            "title": "ขอเลขเด็ด",
            "sub": "เลขเด่นงวดนี้ • 2 ตัว • 3 ตัว",
            "btn_text": "ดูเลขเด็ดงวดนี้ ›",
            "btn_bg": (16, 185, 129, 255),       # Soft Mint Emerald
            "btn_fg": (255, 255, 255),
            "asset": "bear_fortune.jpg"
        },
        # ROW 2 — CUTE PASTEL EXTRAS
        {
            "rect": (34, 858, 816, 1652),
            "bg": (232, 244, 254, 255),          # Soft Baby Sky Blue
            "border": (147, 197, 253, 255),      # Sky Pastel
            "sparkle": (96, 165, 250, 160),
            "tag_text": "เพิ่มเติม",
            "tag_bg": (255, 255, 255, 235),
            "tag_color": (3, 105, 161),
            "title": "หมวดอื่น ๆ",
            "sub": "งาน • เงิน • คู่แท้ • 28 วัน",
            "btn_text": "เลือกหมวดดูดวง ›",
            "btn_bg": (56, 189, 248, 255),       # Soft Sky
            "btn_fg": (255, 255, 255),
            "asset": "card_2_category.jpg"
        },
        {
            "rect": (850, 858, 1650, 1652),
            "bg": (253, 236, 245, 255),          # Soft Strawberry Milk Pink
            "border": (249, 168, 212, 255),      # Pink Pastel
            "sparkle": (244, 114, 182, 160),
            "tag_text": "เลี้ยงกาแฟ",
            "tag_bg": (255, 255, 255, 235),
            "tag_color": (190, 24, 93),
            "title": "สนับสนุนแม่หมอ",
            "sub": "PromptPay QR • บำรุงระบบ",
            "btn_text": "สแกน QR สนับสนุน ›",
            "btn_bg": (244, 114, 182, 255),      # Soft Bubblegum Rose
            "btn_fg": (255, 255, 255),
            "asset": "card_6_support.jpg"
        },
        {
            "rect": (1684, 858, 2466, 1652),
            "bg": (255, 240, 232, 255),          # Soft Peach Sorbet
            "border": (253, 186, 116, 255),      # Peach Pastel
            "sparkle": (251, 146, 60, 160),
            "tag_text": "ดูดวงฟรี",
            "tag_bg": (255, 255, 255, 235),
            "tag_color": (194, 65, 12),
            "title": "แชร์ให้เพื่อน",
            "sub": "ชวนเพื่อนดูดวง • โปสเตอร์",
            "btn_text": "ส่งต่อให้เพื่อน ›",
            "btn_bg": (251, 146, 60, 255),       # Soft Coral Peach
            "btn_fg": (255, 255, 255),
            "asset": "card_4_share.jpg"
        }
    ]

    for c in cards:
        x1, y1, x2, y2 = c["rect"]

        # Soft dreamy card shadow
        draw.rounded_rectangle([x1 + 4, y1 + 8, x2 + 4, y2 + 8], radius=44, fill=(215, 198, 215, 70))

        # Main Pastel Card
        draw.rounded_rectangle([x1, y1, x2, y2], radius=44, fill=c["bg"], outline=c["border"], width=5)

        # Cute Canva 4-point sparkles in top-right corner
        draw_pastel_sparkle(draw, x2 - 68, y1 + 66, 24, c["sparkle"])
        draw_pastel_sparkle(draw, x2 - 112, y1 + 102, 13, c["sparkle"])

        # Cute Soft White Sticker Pill Tag
        tag_str = c["tag_text"]
        tb = draw.textbbox((0, 0), tag_str, font=font_pill)
        pw = (tb[2] - tb[0]) + 46
        ph = 56
        px = x1 + 44
        py = y1 + 42
        draw.rounded_rectangle([px, py, px + pw, py + ph], radius=28, fill=c["tag_bg"], outline=c["border"], width=2)
        draw.text((px + 23, py + 7), tag_str, font=font_pill, fill=c["tag_color"])

        # Crisp Warm Plum Title
        draw.text((x1 + 44, y1 + 132), c["title"], font=font_title, fill=TITLE_DARK)

        # Soft Readable Subtitle
        draw.text((x1 + 46, y1 + 244), c["sub"], font=font_sub, fill=SUB_MUTED)

        # Cute Pill Action Button
        by = y2 - 118
        bw = 385
        bh = 76
        draw.rounded_rectangle([x1 + 44, by, x1 + 44 + bw, by + bh], radius=38, fill=c["btn_bg"])
        draw.text((x1 + 74, by + 13), c["btn_text"], font=font_btn, fill=c["btn_fg"])

        # Adorable 3D Bear Medallion with crisp white sticker rim!
        asset_path = resolve_asset_path(c["asset"])
        if asset_path:
            raw = Image.open(asset_path).convert("RGBA")
            rw, rh = raw.size
            side = min(rw, rh)
            left = (rw - side) // 2
            top = (rh - side) // 2
            raw = raw.crop((left, top, left + side, top + side))

            med_size = 304
            raw = raw.resize((med_size, med_size), Image.Resampling.LANCZOS)

            m_hi = Image.new("L", (med_size * 2, med_size * 2), 0)
            m_draw = ImageDraw.Draw(m_hi)
            m_draw.ellipse([0, 0, med_size * 2, med_size * 2], fill=255)
            mask = m_hi.resize((med_size, med_size), Image.Resampling.LANCZOS)

            mx = x2 - med_size - 34
            my = y2 - med_size - 40

            # Sticker-style crisp white halo + pastel ring
            draw.ellipse([mx - 12, my - 12, mx + med_size + 12, my + med_size + 12], fill=(255, 255, 255, 255), outline=c["border"], width=4)
            img.paste(raw, (mx, my), mask)

    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    img.save(output_path, "PNG")
    jpg_path = os.path.splitext(output_path)[0] + ".jpg"
    rgb_img = img.convert("RGB")
    rgb_img.save(jpg_path, "JPEG", quality=92, optimize=True)
    print(f"Cute Canva Pastel Rich Menu generated: {output_path} ({os.path.getsize(jpg_path)} bytes JPG)")


if __name__ == "__main__":
    generate_pastel_canva_rich_menu(os.path.join(BASE_DIR, "rich_menu.png"))
    generate_pastel_canva_rich_menu(os.path.join(BASE_DIR, "public", "rich_menu.png"))
