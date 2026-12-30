#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Cute Canva-Style Pastel 6-Grid Rich Menu Generator (2500x1686) for PLB Astrology LINE OA.
High-Legibility Mobile-First Edition:
  - Extra-large bold Thai headlines (106-120px) & subtitles (52px) easily readable on small phones
  - Full-width high-contrast pill CTA buttons (52px bold)
  - Adorable 3D polar bear sticker medallions centered at top, soft Canva pastel cards, zero clutter
Row 1 (TOP 3 Most Popular):
  1. ดูดวงรายวัน (Butter Peach)  2. สีเสื้อมงคล (Baby Lavender)  3. ขอเลขเด็ด (Matcha Mint)
Row 2 (Popular Extras):
  4. หมวดอื่น ๆ (Baby Sky)       5. สนับสนุนแม่หมอ (Strawberry Pink) 6. แชร์ให้เพื่อน (Peach Sorbet)
"""

from PIL import Image, ImageDraw, ImageFont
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


def load_font(path: str, size: int, fallback: str = "C:/Windows/Fonts/tahomabd.ttf"):
    if os.path.exists(path):
        return ImageFont.truetype(path, size)
    return ImageFont.truetype(fallback, size)


def fit_font(draw, text: str, font_path: str, max_width: int, start_size: int, min_size: int = 40):
    """Pick the largest font size that fits cleanly within max_width."""
    size = start_size
    while size >= min_size:
        f = load_font(font_path, size)
        bbox = draw.textbbox((0, 0), text, font=f)
        if (bbox[2] - bbox[0]) <= max_width:
            return f
        size -= 2
    return load_font(font_path, min_size)


def draw_centered_text(draw, cx: int, cy: int, text: str, font, fill):
    """Draw text centered horizontally and vertically around (cx, cy)."""
    bbox = draw.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    tx = cx - tw / 2 - bbox[0]
    ty = cy - th / 2 - bbox[1]
    draw.text((tx, ty), text, font=font, fill=fill)


def generate_pastel_canva_rich_menu(output_path="rich_menu.png"):
    # Soft warm creamy-blush Canva background
    img = Image.new("RGBA", (WIDTH, HEIGHT), (255, 249, 245, 255))
    draw = ImageDraw.Draw(img)

    font_pill = load_font(FONT_BOLD_PATH, 40)

    # High-contrast warm dark plum for effortless mobile reading
    TITLE_DARK = (46, 28, 66)
    SUB_DARK = (86, 66, 108)

    cards = [
        # ROW 1 — TOP 3 MOST POPULAR (Dreamy Canva Pastels)
        {
            "rect": (30, 30, 818, 824),
            "bg": (255, 244, 217, 255),          # Soft Butter Cream
            "border": (251, 191, 36, 255),       # Honey Pastel
            "sparkle": (245, 158, 11, 190),
            "tag_text": "ฮิต #1",
            "tag_bg": (255, 255, 255, 245),
            "tag_color": (180, 83, 9),
            "title": "ดูดวงรายวัน",
            "sub": "ภาพรวม • งาน • เงิน • รัก",
            "btn_text": "เปิดดูดวงวันนี้ ›",
            "btn_bg": (217, 119, 6, 255),        # Rich Warm Amber (high contrast with white!)
            "btn_fg": (255, 255, 255),
            "asset": "card_1_summary.jpg"
        },
        {
            "rect": (848, 30, 1652, 824),
            "bg": (243, 236, 255, 255),          # Soft Baby Lavender
            "border": (196, 181, 253, 255),      # Lilac Pastel
            "sparkle": (139, 92, 246, 180),
            "tag_text": "ฮิต #2",
            "tag_bg": (255, 255, 255, 245),
            "tag_color": (109, 40, 217),
            "title": "สีเสื้อมงคล",
            "sub": "เสริมดวง • เงิน • กาลกิณี",
            "btn_text": "เช็กสีเสื้อวันนี้ ›",
            "btn_bg": (124, 58, 237, 255),       # Rich Lavender Violet
            "btn_fg": (255, 255, 255),
            "asset": "bear_wardrobe.jpg"
        },
        {
            "rect": (1682, 30, 2470, 824),
            "bg": (226, 249, 239, 255),          # Soft Matcha Mint
            "border": (110, 231, 183, 255),      # Mint Pastel
            "sparkle": (16, 185, 129, 180),
            "tag_text": "ฮิต #3",
            "tag_bg": (255, 255, 255, 245),
            "tag_color": (4, 120, 87),
            "title": "ขอเลขเด็ด",
            "sub": "เลขเด่นงวดนี้ • 2-3 ตัว",
            "btn_text": "ดูเลขเด็ดงวดนี้ ›",
            "btn_bg": (5, 150, 105, 255),        # Rich Mint Emerald
            "btn_fg": (255, 255, 255),
            "asset": "bear_fortune.jpg"
        },
        # ROW 2 — CUTE PASTEL EXTRAS
        {
            "rect": (30, 856, 818, 1656),
            "bg": (232, 244, 254, 255),          # Soft Baby Sky Blue
            "border": (147, 197, 253, 255),      # Sky Pastel
            "sparkle": (56, 189, 248, 180),
            "tag_text": "เพิ่มเติม",
            "tag_bg": (255, 255, 255, 245),
            "tag_color": (3, 105, 161),
            "title": "หมวดอื่น ๆ",
            "sub": "คู่แท้ • 28 วัน • เซียมซี",
            "btn_text": "เลือกหมวดดูดวง ›",
            "btn_bg": (2, 132, 199, 255),        # Rich Ocean Sky
            "btn_fg": (255, 255, 255),
            "asset": "card_2_category.jpg"
        },
        {
            "rect": (848, 856, 1652, 1656),
            "bg": (253, 236, 245, 255),          # Soft Strawberry Milk Pink
            "border": (249, 168, 212, 255),      # Pink Pastel
            "sparkle": (236, 72, 153, 180),
            "tag_text": "กาแฟ",
            "tag_bg": (255, 255, 255, 245),
            "tag_color": (190, 24, 93),
            "title": "สนับสนุนแม่หมอ",
            "sub": "PromptPay QR บำรุงระบบ",
            "btn_text": "สแกน QR สนับสนุน ›",
            "btn_bg": (219, 39, 119, 255),       # Rich Berry Rose
            "btn_fg": (255, 255, 255),
            "asset": "card_6_support.jpg"
        },
        {
            "rect": (1682, 856, 2470, 1656),
            "bg": (255, 240, 232, 255),          # Soft Peach Sorbet
            "border": (253, 186, 116, 255),      # Peach Pastel
            "sparkle": (249, 115, 22, 180),
            "tag_text": "ฟรี",
            "tag_bg": (255, 255, 255, 245),
            "tag_color": (194, 65, 12),
            "title": "แชร์ให้เพื่อน",
            "sub": "ชวนเพื่อนดูดวงฟรี",
            "btn_text": "ส่งต่อให้เพื่อน ›",
            "btn_bg": (234, 88, 12, 255),        # Rich Warm Coral
            "btn_fg": (255, 255, 255),
            "asset": "card_4_share.jpg"
        }
    ]

    for c in cards:
        x1, y1, x2, y2 = c["rect"]
        cw = x2 - x1
        cx = (x1 + x2) // 2

        # Soft dreamy card shadow
        draw.rounded_rectangle([x1 + 4, y1 + 8, x2 + 4, y2 + 8], radius=44, fill=(215, 198, 215, 75))

        # Main Pastel Card
        draw.rounded_rectangle([x1, y1, x2, y2], radius=44, fill=c["bg"], outline=c["border"], width=6)

        # Cute Canva 4-point sparkles in top-right corner
        draw_pastel_sparkle(draw, x2 - 66, y1 + 66, 26, c["sparkle"])
        draw_pastel_sparkle(draw, x2 - 114, y1 + 108, 14, c["sparkle"])

        # Cute Soft White Sticker Pill Tag (top-left, compact so zero overlap with centered bear)
        tag_str = c["tag_text"]
        tb = draw.textbbox((0, 0), tag_str, font=font_pill)
        pw = (tb[2] - tb[0]) + 48
        ph = 64
        px = x1 + 30
        py = y1 + 30
        draw.rounded_rectangle([px, py, px + pw, py + ph], radius=32, fill=c["tag_bg"], outline=c["border"], width=3)
        draw_centered_text(draw, px + pw // 2, py + ph // 2 - 2, tag_str, font_pill, c["tag_color"])

        # Adorable 3D Bear Medallion centered at top
        med_size = 250
        mx = cx - med_size // 2
        my = y1 + 34
        asset_path = resolve_asset_path(c["asset"])
        if asset_path:
            raw = Image.open(asset_path).convert("RGBA")
            rw, rh = raw.size
            side = min(rw, rh)
            left = (rw - side) // 2
            top = (rh - side) // 2
            raw = raw.crop((left, top, left + side, top + side))
            raw = raw.resize((med_size, med_size), Image.Resampling.LANCZOS)

            m_hi = Image.new("L", (med_size * 2, med_size * 2), 0)
            m_draw = ImageDraw.Draw(m_hi)
            m_draw.ellipse([0, 0, med_size * 2, med_size * 2], fill=255)
            mask = m_hi.resize((med_size, med_size), Image.Resampling.LANCZOS)

            # Sticker-style crisp white halo + pastel ring
            draw.ellipse([mx - 12, my - 12, mx + med_size + 12, my + med_size + 12], fill=(255, 255, 255, 255), outline=c["border"], width=5)
            img.paste(raw, (mx, my), mask)

        # GIANT, ULTRA-LEGIBLE BOLD TITLE (auto-fit up to 116px within card width)
        font_title = fit_font(draw, c["title"], FONT_BOLD_PATH, max_width=cw - 56, start_size=116, min_size=88)
        draw_centered_text(draw, cx, y1 + 392, c["title"], font_title, TITLE_DARK)

        # LARGE, CLEAR HIGH-CONTRAST SUBTITLE (auto-fit up to 54px)
        font_sub = fit_font(draw, c["sub"], FONT_MED_PATH, max_width=cw - 60, start_size=54, min_size=42)
        draw_centered_text(draw, cx, y1 + 528, c["sub"], font_sub, SUB_DARK)

        # FULL-WIDTH HIGH-CONTRAST PILL CTA BUTTON (large 52px bold white text!)
        bw = cw - 72
        bh = 116
        bx = x1 + 36
        by = y2 - bh - 34
        draw.rounded_rectangle([bx, by, bx + bw, by + bh], radius=58, fill=c["btn_bg"])
        font_btn = fit_font(draw, c["btn_text"], FONT_BOLD_PATH, max_width=bw - 44, start_size=54, min_size=42)
        draw_centered_text(draw, cx, by + bh // 2 - 2, c["btn_text"], font_btn, c["btn_fg"])

    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    img.save(output_path, "PNG")
    jpg_path = os.path.splitext(output_path)[0] + ".jpg"
    rgb_img = img.convert("RGB")
    rgb_img.save(jpg_path, "JPEG", quality=92, optimize=True)
    print(f"High-Legibility Canva Pastel Rich Menu generated: {output_path} ({os.path.getsize(jpg_path)} bytes JPG)")


if __name__ == "__main__":
    generate_pastel_canva_rich_menu(os.path.join(BASE_DIR, "rich_menu.png"))
    generate_pastel_canva_rich_menu(os.path.join(BASE_DIR, "public", "rich_menu.png"))
