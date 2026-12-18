#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Helper script to automatically register and upload the clean Top-3 Rich Menu to LINE Messaging API.
Usage:
  python setup_line_rich_menu.py [CHANNEL_ACCESS_TOKEN]
If omitted, automatically acquires a fresh OAuth token via line_bot_engine.get_channel_access_token().
"""

import sys
import os
import json
import urllib.request

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE_DIR)
IMAGE_PATH = os.path.join(BASE_DIR, "rich_menu.png")

RICH_MENU_SCHEMA = {
    "size": {
        "width": 2500,
        "height": 1686
    },
    "selected": True,
    "name": "PLB Horoscope Clean Top3 6-Grid v2",
    "chatBarText": "🔮 เมนูดูดวง",
    "areas": [
        # ROW 1: TOP 3 MOST POPULAR
        # 1. Top-Left: ดูดวงรายวัน
        {
            "bounds": {"x": 0, "y": 0, "width": 833, "height": 843},
            "action": {
                "type": "message",
                "label": "ดูดวงรายวัน",
                "text": "สรุปดวงประจำวัน"
            }
        },
        # 2. Top-Center: สีเสื้อมงคล
        {
            "bounds": {"x": 833, "y": 0, "width": 834, "height": 843},
            "action": {
                "type": "message",
                "label": "สีเสื้อมงคล",
                "text": "สีเสื้อมงคล"
            }
        },
        # 3. Top-Right: ขอเลขเด็ด
        {
            "bounds": {"x": 1667, "y": 0, "width": 833, "height": 843},
            "action": {
                "type": "message",
                "label": "ขอเลขเด็ด",
                "text": "ขอเลขเด็ด"
            }
        },
        # ROW 2: SECONDARY POPULAR FEATURES
        # 4. Bottom-Left: หมวดอื่น ๆ
        {
            "bounds": {"x": 0, "y": 843, "width": 833, "height": 843},
            "action": {
                "type": "message",
                "label": "หมวดอื่น ๆ",
                "text": "เลือกหมวดอยากจะดูหมวดไหน"
            }
        },
        # 5. Bottom-Center: สนับสนุนแม่หมอ (PromptPay QR)
        {
            "bounds": {"x": 833, "y": 843, "width": 834, "height": 843},
            "action": {
                "type": "message",
                "label": "สนับสนุนแม่หมอ",
                "text": "สนับสนุนแม่หมอ"
            }
        },
        # 6. Bottom-Right: แชร์ให้เพื่อน
        {
            "bounds": {"x": 1667, "y": 843, "width": 833, "height": 843},
            "action": {
                "type": "message",
                "label": "แชร์ให้เพื่อน",
                "text": "แชร์ให้เพื่อน"
            }
        }
    ]
}

def setup_rich_menu(access_token: str = ""):
    if not access_token:
        from line_bot_engine import get_channel_access_token
        access_token = get_channel_access_token(force_refresh=True)

    if not access_token:
        print("Error: Missing Channel Access Token.")
        return False

    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }

    # Step 1: Create Rich Menu
    print("1. Creating Clean Top-3 Rich Menu via LINE API...")
    req = urllib.request.Request(
        "https://api.line.me/v2/bot/richmenu",
        data=json.dumps(RICH_MENU_SCHEMA, ensure_ascii=False).encode("utf-8"),
        headers=headers,
        method="POST"
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            rich_menu_id = data.get("richMenuId")
            print(f"   Rich Menu created! ID: {rich_menu_id}")
    except Exception as e:
        print(f"Failed to create Rich Menu: {e}")
        return False

    # Step 2: Upload Rich Menu Image
    jpg_path = os.path.join(BASE_DIR, "rich_menu.jpg")
    if os.path.exists(jpg_path) and os.path.getsize(jpg_path) < 1000000:
        upload_img_path = jpg_path
        content_type = "image/jpeg"
    else:
        upload_img_path = IMAGE_PATH
        content_type = "image/png"

    print(f"2. Uploading Rich Menu image ({os.path.basename(upload_img_path)}, {os.path.getsize(upload_img_path)} bytes)...")
    if not os.path.exists(upload_img_path):
        print(f"Error: Image file not found at {upload_img_path}")
        return False

    with open(upload_img_path, "rb") as f:
        img_bytes = f.read()

    img_headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": content_type
    }
    upload_url = f"https://api-data.line.me/v2/bot/richmenu/{rich_menu_id}/content"
    req_upload = urllib.request.Request(upload_url, data=img_bytes, headers=img_headers, method="POST")
    try:
        with urllib.request.urlopen(req_upload, timeout=20) as resp:
            print("   Image uploaded successfully!")
    except Exception as e:
        print(f"Failed to upload image: {e}")
        return False

    # Step 3: Set as Default Rich Menu
    print("3. Setting as default Rich Menu for all users...")
    default_url = f"https://api.line.me/v2/bot/user/all/richmenu/{rich_menu_id}"
    req_default = urllib.request.Request(default_url, data=b"", headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req_default, timeout=15) as resp:
            print("   Set as default Rich Menu successfully!")
    except Exception as e:
        print(f"Failed to set default Rich Menu: {e}")
        return False

    print("\nALL DONE! Clean Top-3 Rich Menu is now LIVE on LINE OA!")
    return True


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    token = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("LINE_CHANNEL_ACCESS_TOKEN", "")
    ok = setup_rich_menu(token)
    if not ok:
        sys.exit(1)
