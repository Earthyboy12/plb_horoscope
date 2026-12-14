#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Clean, Modern, Eye-Friendly 6-Grid Rich Menu Generator (2500x1686) for PLB Astrology LINE OA.
Row 1 (TOP 3 Most Popular):
  1. ดูดวงรายวัน  2. สีเสื้อมงคล  3. ขอเลขเด็ด
Row 2 (Popular Extras):
  4. หมวดอื่น ๆ   5. เซียมซี 99 ใบ  6. แชร์ให้เพื่อน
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


def generate_clean_rich_menu(output_path="rich_menu.png"):
    # Calm deep midnight slate background
    img = Image.new("RGBA", (WIDTH, HEIGHT), (10, 15, 28, 255))
    draw = ImageDraw.Draw(img)

    if os.path.exists(FONT_BOLD_PATH):
        font_title = ImageFont.truetype(FONT_BOLD_PATH, 74)
        font_sub = ImageFont.truetype(FONT_MED_PATH, 34)
        font_pill = ImageFont.truetype(FONT_BOLD_PATH, 30)
        font_btn = ImageFont.truetype(FONT_BOLD_PATH, 34)
    else:
        font_title = ImageFont.truetype("C:/Windows/Fonts/tahomabd.ttf", 70)
        font_sub = ImageFont.truetype("C:/Windows/Fonts/tahoma.ttf", 32)
        font_pill = font_title
        font_btn = font_title

    # Clean 6 Grid Cards (3 columns x 2 rows) with calm hierarchy:
    # Row 1 has prominent Top-3 accents; Row 2 has calmer secondary slate styling
    cards = [
        # ROW 1 — TOP 3 MOST POPULAR
        {
            "rect": (34, 34, 816, 822),
            "bg": (22, 31, 52, 255),
            "border": (251, 191, 36, 220),
            "border_w": 5,
            "tag_text": "ยอดนิยม #1",
            "tag_bg": (58, 44, 18, 255),
            "tag_color": (253, 224, 71),
            "title": "ดูดวงรายวัน",
            "sub": "ภาพรวม • งาน • เงิน • รัก",
            "btn_text": "เปิดดูดวงวันนี้ ›",
            "btn_bg": (217, 119, 6, 255),
            "btn_fg": (255, 255, 255),
            "asset": "card_1_summary.jpg"
        },
        {
            "rect": (850, 34, 1650, 822),
            "bg": (22, 31, 52, 255),
            "border": (129, 140, 248, 220),
            "border_w": 5,
            "tag_text": "ยอดนิยม #2",
            "tag_bg": (34, 38, 78, 255),
            "tag_color": (165, 180, 252),
            "title": "สีเสื้อมงคล",
            "sub": "เสริมงาน • เงิน • กาลกิณี",
            "btn_text": "เช็กสีเสื้อวันนี้ ›",
            "btn_bg": (79, 70, 229, 255),
            "btn_fg": (255, 255, 255),
            "asset": "bear_wardrobe.jpg"
        },
        {
            "rect": (1684, 34, 2466, 822),
            "bg": (22, 31, 52, 255),
            "border": (52, 211, 153, 220),
            "border_w": 5,
            "tag_text": "ยอดนิยม #3",
            "tag_bg": (16, 56, 48, 255),
            "tag_color": (110, 231, 183),
            "title": "ขอเลขเด็ด",
            "sub": "เลขเด่นงวดนี้ • 2 ตัว • 3 ตัว",
            "btn_text": "ดูเลขเด็ดงวดนี้ ›",
            "btn_bg": (5, 150, 105, 255),
            "btn_fg": (255, 255, 255),
            "asset": "bear_fortune.jpg"
        },
        # ROW 2 — SECONDARY POPULAR FEATURES (Calmer Slate Cards)
        {
            "rect": (34, 858, 816, 1652),
            "bg": (17, 24, 39, 255),
            "border": (71, 85, 105, 190),
            "border_w": 3,
            "tag_text": "เพิ่มเติม",
            "tag_bg": (30, 41, 59, 255),
            "tag_color": (147, 197, 253),
            "title": "หมวดอื่น ๆ",
            "sub": "งาน • เงิน • คู่แท้ • 28 วัน",
            "btn_text": "เลือกหมวดดูดวง ›",
            "btn_bg": (30, 41, 59, 255),
            "btn_fg": (226, 232, 240),
            "asset": "card_2_category.jpg"
        },
        {
            "rect": (850, 858, 1650, 1652),
            "bg": (17, 24, 39, 255),
            "border": (71, 85, 105, 190),
            "border_w": 3,
            "tag_text": "99 ใบมงคล",
            "tag_bg": (30, 41, 59, 255),
            "tag_color": (252, 165, 165),
            "title": "เสี่ยงเซียมซี",
            "sub": "เขย่ารับคำทำนายประจำวัน",
            "btn_text": "เขย่าเซียมซี ›",
            "btn_bg": (30, 41, 59, 255),
            "btn_fg": (226, 232, 240),
            "asset": "card_5_siamsee.jpg"
        },
        {
            "rect": (1684, 858, 2466, 1652),
            "bg": (17, 24, 39, 255),
            "border": (71, 85, 105, 190),
            "border_w": 3,
            "tag_text": "ดูดวงฟรี",
            "tag_bg": (30, 41, 59, 255),
            "tag_color": (249, 168, 212),
            "title": "แชร์ให้เพื่อน",
            "sub": "ชวนเพื่อนดูดวง • โปสเตอร์",
            "btn_text": "ส่งต่อให้เพื่อน ›",
            "btn_bg": (30, 41, 59, 255),
            "btn_fg": (226, 232, 240),
            "asset": "card_4_share.jpg"
        }
    ]

    for c in cards:
        x1, y1, x2, y2 = c["rect"]
        draw.rounded_rectangle([x1, y1, x2, y2], radius=36, fill=c["bg"], outline=c["border"], width=c["border_w"])

        # Clean Tag Pill (no emoji glyph boxes that Pillow can't render!)
        tag_str = c["tag_text"]
        tb = draw.textbbox((0, 0), tag_str, font=font_pill)
        pw = (tb[2] - tb[0]) + 44
        ph = 54
        px = x1 + 42
        py = y1 + 42
        draw.rounded_rectangle([px, py, px + pw, py + ph], radius=27, fill=c["tag_bg"])
        draw.text((px + 22, py + 7), tag_str, font=font_pill, fill=c["tag_color"])

        # Main Title (Crisp, Bold, Generous Breathing Room)
        draw.text((x1 + 42, y1 + 132), c["title"], font=font_title, fill=(255, 255, 255))

        # Subtitle
        draw.text((x1 + 44, y1 + 244), c["sub"], font=font_sub, fill=(186, 198, 214))

        # Clean Action Button
        by = y2 - 116
        bw = 385
        bh = 74
        draw.rounded_rectangle([x1 + 42, by, x1 + 42 + bw, by + bh], radius=22, fill=c["btn_bg"])
        draw.text((x1 + 68, by + 13), c["btn_text"], font=font_btn, fill=c["btn_fg"])

        # 3D Mascot Circular Medallion on bottom-right/right
        asset_path = resolve_asset_path(c["asset"])
        if asset_path:
            raw = Image.open(asset_path).convert("RGBA")
            # Center-crop to square cleanly before resizing
            rw, rh = raw.size
            side = min(rw, rh)
            left = (rw - side) // 2
            top = (rh - side) // 2
            raw = raw.crop((left, top, left + side, top + side))

            med_size = 310
            raw = raw.resize((med_size, med_size), Image.Resampling.LANCZOS)

            m_hi = Image.new("L", (med_size * 2, med_size * 2), 0)
            m_draw = ImageDraw.Draw(m_hi)
            m_draw.ellipse([0, 0, med_size * 2, med_size * 2], fill=255)
            mask = m_hi.resize((med_size, med_size), Image.Resampling.LANCZOS)

            mx = x2 - med_size - 32
            my = y2 - med_size - 40

            draw.ellipse([mx - 5, my - 5, mx + med_size + 5, my + med_size + 5], outline=c["border"], width=4)
            img.paste(raw, (mx, my), mask)

    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    img.save(output_path, "PNG")
    jpg_path = os.path.splitext(output_path)[0] + ".jpg"
    rgb_img = img.convert("RGB")
    rgb_img.save(jpg_path, "JPEG", quality=92, optimize=True)
    print(f"Clean Top-3 Rich Menu generated: {output_path} ({os.path.getsize(jpg_path)} bytes JPG)")


if __name__ == "__main__":
    generate_clean_rich_menu(os.path.join(BASE_DIR, "rich_menu.png"))
    generate_clean_rich_menu(os.path.join(BASE_DIR, "public", "rich_menu.png"))
