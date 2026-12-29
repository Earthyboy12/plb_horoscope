#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LINE Flex Message Builder for PLB Thai Astrology Bot
Produces pixel-perfect, dark cosmic & luxury gold themed Flex Messages.
Compatible with LINE Messaging API specifications.
"""

import datetime
import re

def build_new_friend_welcome_flex(liff_url: str, web_url: str = "https://plb-horoscope.vercel.app") -> dict:
    """Build a cute Canva-pastel welcome onboarding card for new LINE OA friends."""
    web_url = web_url or "https://plb-horoscope.vercel.app"
    return {
        "type": "flex",
        "altText": "🐻‍❄️ ยินดีต้อนรับเพื่อนใหม่สู่น้องหมีแม่หมอพยากรณ์ ✨",
        "contents": {
            "type": "bubble",
            "size": "mega",
            "hero": {
                "type": "image",
                "url": f"{web_url}/bear_welcome.jpg",
                "size": "full",
                "aspectRatio": "16:9",
                "aspectMode": "cover",
                "action": {
                    "type": "uri",
                    "uri": liff_url
                }
            },
            "header": {
                "type": "box",
                "layout": "vertical",
                "backgroundColor": "#FDF2F8",
                "paddingAll": "18px",
                "contents": [
                    {
                        "type": "box",
                        "layout": "horizontal",
                        "alignItems": "center",
                        "contents": [
                            {"type": "text", "text": "🐻‍❄️ ยินดีต้อนรับเพื่อนใหม่ ✨", "weight": "bold", "color": "#BE185D", "size": "md", "flex": 1},
                            {"type": "text", "text": "PLB โหราศาสตร์", "color": "#9D174D", "size": "xxs", "align": "end", "flex": 0}
                        ]
                    },
                    {"type": "text", "text": "น้องหมีแม่หมอ • เช็กดวง สีเสื้อ และเลขเด็ดได้ฟรีทุกวัน", "color": "#6B5B7B", "size": "xs", "margin": "xs", "wrap": True}
                ]
            },
            "body": {
                "type": "box",
                "layout": "vertical",
                "backgroundColor": "#FFFFFF",
                "paddingAll": "18px",
                "spacing": "md",
                "contents": [
                    {
                        "type": "text",
                        "text": "สวัสดีครับ! น้องหมียินดีที่ได้รู้จักน้าา 💖",
                        "weight": "bold",
                        "size": "md",
                        "color": "#3D2C4E"
                    },
                    {
                        "type": "box",
                        "layout": "vertical",
                        "backgroundColor": "#FFFBF5",
                        "borderColor": "#FDE68A",
                        "borderWidth": "1.5px",
                        "cornerRadius": "16px",
                        "paddingAll": "14px",
                        "spacing": "xs",
                        "contents": [
                            {"type": "text", "text": "✨ 3 เมนูยอดนิยมที่เช็กได้ฟรีทุกวัน:", "weight": "bold", "size": "xs", "color": "#B45309"},
                            {"type": "text", "text": "🌟 ดูดวงรายวัน — ภาพรวม งาน เงิน รัก สุขภาพ", "size": "xs", "color": "#4A3B5C", "wrap": True},
                            {"type": "text", "text": "👕 สีเสื้อมงคล — เสริมงาน เงิน เสน่ห์ & กาลกิณี", "size": "xs", "color": "#4A3B5C", "wrap": True},
                            {"type": "text", "text": "🎰 ขอเลขเด็ด — เลขเด่นประจำงวด 2 ตัว & 3 ตัว", "size": "xs", "color": "#4A3B5C", "wrap": True}
                        ]
                    },
                    {
                        "type": "box",
                        "layout": "vertical",
                        "backgroundColor": "#ECFDF5",
                        "borderColor": "#A7F3D0",
                        "borderWidth": "1px",
                        "cornerRadius": "12px",
                        "paddingAll": "10px",
                        "contents": [
                            {"type": "text", "text": "🛡️ ปลอดภัย 100% เจ้าของแอปไม่เก็บข้อมูลส่วนตัวใด ๆ", "size": "xxs", "color": "#047857", "weight": "bold", "wrap": True}
                        ]
                    }
                ]
            },
            "footer": {
                "type": "box",
                "layout": "vertical",
                "backgroundColor": "#FFFBF7",
                "paddingAll": "14px",
                "spacing": "sm",
                "contents": [
                    {
                        "type": "button",
                        "style": "primary",
                        "color": "#EC4899",
                        "height": "sm",
                        "action": {
                            "type": "uri",
                            "label": "🌟 แตะผูกดวง & เริ่มต้นใช้งาน",
                            "uri": liff_url
                        }
                    },
                    {
                        "type": "button",
                        "style": "secondary",
                        "color": "#FCE7F3",
                        "height": "sm",
                        "action": {
                            "type": "message",
                            "label": "👥 ชวนเพื่อนดูดวงฟรี",
                            "text": "โปสเตอร์"
                        }
                    }
                ]
            }
        },
        "quickReply": get_category_quick_reply()
    }

def build_welcome_flex(liff_url: str) -> dict:
    """Build a welcoming onboarding card prompting the user to register birth info."""
    return {
        "type": "flex",
        "altText": "ยินดีต้อนรับสู่ PLB โหราศาสตร์ 🔮",
        "contents": {
            "type": "bubble",
            "size": "mega",
            "header": {
                "type": "box",
                "layout": "vertical",
                "backgroundColor": "#0b0f19",
                "paddingAll": "20px",
                "contents": [
                    {
                        "type": "box",
                        "layout": "horizontal",
                        "contents": [
                            {"type": "text", "text": "🔮 PLB โหราศาสตร์", "weight": "bold", "color": "#f59e0b", "size": "md", "flex": 1},
                            {"type": "text", "text": "โหราศาสตร์ไทยชั้นสูง", "color": "#94a3b8", "size": "xs", "align": "end"}
                        ]
                    }
                ]
            },
            "body": {
                "type": "box",
                "layout": "vertical",
                "backgroundColor": "#0f172a",
                "paddingAll": "20px",
                "contents": [
                    {"type": "text", "text": "ยินดีต้อนรับสู่ระบบดูดวงส่วนบุคคล ✨", "weight": "bold", "size": "lg", "color": "#f8fafc", "wrap": True},
                    {"type": "text", "text": "คำนวณลัคนาและตำแหน่งดาวจรตามพิกัดดาราศาสตร์จริง ละเอียดถึงระดับเขต/อำเภอ", "size": "sm", "color": "#cbd5e1", "wrap": True, "margin": "md"},
                    {
                        "type": "box",
                        "layout": "vertical",
                        "margin": "lg",
                        "backgroundColor": "#1e293b",
                        "cornerRadius": "12px",
                        "paddingAll": "14px",
                        "contents": [
                            {"type": "text", "text": "🌟 ฟีเจอร์ที่คุณจะได้รับ:", "weight": "bold", "size": "xs", "color": "#fbbf24"},
                            {"type": "text", "text": "• คำนวณลัคนาราศีแม่นยำด้วยอันโตนาทีสามัญ", "size": "xs", "color": "#94a3b8", "margin": "xs"},
                            {"type": "text", "text": "• สรุปดวงรายวัน 4 ด้าน (งาน, เงิน, รัก, สุขภาพ)", "size": "xs", "color": "#94a3b8", "margin": "xs"},
                            {"type": "text", "text": "• ปรับเปลี่ยนสถานที่จรได้ทุกวันตามที่คุณเดินทาง", "size": "xs", "color": "#94a3b8", "margin": "xs"},
                            {"type": "text", "text": "• เลขมงคล, สีมงคล, ทิศมงคล และเคล็ดลับเสริมดวง", "size": "xs", "color": "#94a3b8", "margin": "xs"}
                        ]
                    },
                    # Privacy & Data Security Guarantee Box
                    {
                        "type": "box",
                        "layout": "vertical",
                        "margin": "md",
                        "backgroundColor": "#06281e",
                        "borderColor": "#10b981",
                        "borderWidth": "1px",
                        "cornerRadius": "10px",
                        "paddingAll": "12px",
                        "contents": [
                            {
                                "type": "box",
                                "layout": "horizontal",
                                "contents": [
                                    {"type": "text", "text": "🛡️ คำยืนยันความปลอดภัย & ความเป็นส่วนตัว", "weight": "bold", "size": "xs", "color": "#86efac", "flex": 1}
                                ]
                            },
                            {"type": "text", "text": "เจ้าของแอปไม่มีการบันทึกหรือเก็บข้อมูลส่วนตัวใด ๆ ทั้งสิ้น ข้อมูลวันเวลาเกิดใช้เพื่อคำนวณตำแหน่งดวงดาวบนอุปกรณ์ของคุณเท่านั้น ปลอดภัย 100% สบายใจไม่ต้องกังวลครับ 🔒✨", "size": "xxs", "color": "#a7f3d0", "wrap": True, "margin": "xs"}
                        ]
                    },
                    {"type": "text", "text": "กรุณาลงทะเบียนข้อมูลวันเกิดและสถานที่เกิด เพื่อเริ่มคำนวณดวงชะตาเฉพาะตัวของคุณ 👇", "size": "xs", "color": "#38bdf8", "wrap": True, "margin": "md"}
                ]
            },
            "footer": {
                "type": "box",
                "layout": "vertical",
                "backgroundColor": "#0b0f19",
                "paddingAll": "16px",
                "contents": [
                    {
                        "type": "button",
                        "style": "primary",
                        "color": "#f59e0b",
                        "action": {
                            "type": "uri",
                            "label": "🌟 ลงทะเบียนข้อมูลดวงชะตา",
                            "uri": liff_url
                        }
                    }
                ]
            }
        }
    }

def make_progress_bar(score: int, fill_color: str = "#fbbf24", bg_color: str = "#1e293b", height: str = "8px") -> dict:
    """Create a sleek visual vector progress bar using Flex boxes."""
    fill_flex = max(1, min(100, int(score)))
    empty_flex = max(1, 100 - fill_flex)
    return {
        "type": "box",
        "layout": "horizontal",
        "height": height,
        "backgroundColor": bg_color,
        "cornerRadius": "99px",
        "contents": [
            {
                "type": "box",
                "layout": "vertical",
                "backgroundColor": fill_color,
                "flex": fill_flex,
                "height": height,
                "cornerRadius": "99px",
                "contents": [{"type": "filler"}]
            },
            {
                "type": "box",
                "layout": "vertical",
                "flex": empty_flex,
                "contents": [{"type": "filler"}]
            }
        ]
    }

def get_postback_meta(user: dict) -> str:
    """Generate compact postback metadata preserving birth chart and user stats across stateless requests."""
    if not user:
        return ""
    b_date = user.get("birth_date", "1995-08-12")
    b_time = user.get("birth_time", "08:30")
    b_prov = user.get("birth_province", "กรุงเทพมหานคร")
    t_prov = user.get("transit_province", b_prov)
    try:
        cc = int(user.get("check_count", 1))
    except (ValueError, TypeError):
        cc = 1
    try:
        st = int(user.get("streak", 1))
    except (ValueError, TypeError):
        st = 1
    try:
        xp = int(user.get("xp", 0))
    except (ValueError, TypeError):
        xp = 0
    try:
        lvl = int(user.get("level", 1))
    except (ValueError, TypeError):
        lvl = 1
    ld = user.get("last_check_date", "")
    name = user.get("name", "ผู้ใช้")
    return f"&b={b_date}&t={b_time}&p={b_prov}&tp={t_prov}&cc={cc}&st={st}&ld={ld}&n={name}&xp={xp}&lvl={lvl}"


def make_liff_url(base_url: str, user: dict = None, extra_query: str = "") -> str:
    """Build a LIFF URL embedding user id, check_count, streak, xp, and birth chart parameters safely."""
    if not base_url:
        return ""
    import urllib.parse
    user = user or {}
    uid = user.get("line_user_id") or ""
    cc = user.get("check_count") or 0
    st = user.get("streak") or 1
    xp = user.get("xp") or 0
    lvl = user.get("level") or 1
    ld = user.get("last_check_date") or ""
    n_raw = user.get("name") or "ผู้ใช้"
    if str(n_raw).lower() in ("none", "undefined", "null", ""):
        n_raw = "ผู้ใช้"
    n = urllib.parse.quote(str(n_raw))
    
    b = user.get("birth_date") or ""
    if str(b).lower() in ("none", "undefined", "null"):
        b = ""
        
    t = user.get("birth_time") or ""
    if str(t).lower() in ("none", "undefined", "null"):
        t = ""
        
    p_raw = user.get("birth_province") or "กรุงเทพมหานคร"
    if str(p_raw).lower() in ("none", "undefined", "null", ""):
        p_raw = "กรุงเทพมหานคร"
    p = urllib.parse.quote(str(p_raw))
    
    tp_raw = user.get("transit_province") or p_raw
    if str(tp_raw).lower() in ("none", "undefined", "null", ""):
        tp_raw = p_raw
    tp = urllib.parse.quote(str(tp_raw))
    
    clean_base = base_url.split("?")[0]
    query_parts = [f"userId={uid}", f"cc={cc}", f"st={st}", f"ld={ld}", f"n={n}", f"p={p}", f"tp={tp}", f"xp={xp}", f"lvl={lvl}"]
    if b:
        query_parts.append(f"b={b}")
    if t:
        query_parts.append(f"t={t}")
        
    res = f"{clean_base}?{'&'.join(query_parts)}"
    if extra_query:
        if extra_query.startswith("#"):
            res += extra_query
        else:
            res += f"&{extra_query.lstrip('&')}"
    return res

def build_daily_summary_flex(user: dict, horoscope: dict, liff_url: str = "", web_url: str = "https://plb-horoscope.vercel.app") -> dict:
    """Build a cute Canva-pastel Daily Summary Flex Card with instant Top 3 access."""
    web_url = web_url or "https://plb-horoscope.vercel.app"
    liff_url = liff_url or f"{web_url}/liff-register.html"
    
    natal = horoscope.get("natalChart", {})
    asc = natal.get("ascendant", {})
    asc_name = asc.get("signName", "เมษ")
    
    transit = horoscope.get("transitLocation", {})
    transit_prov = transit.get("province", "กรุงเทพมหานคร")
    if transit.get("isAbroad"):
        t_flag = transit.get("countryFlag") or "🌍"
        t_tz = transit.get("tzLabel") or ""
        transit_display = f"{t_flag} {transit_prov}" + (f" ({t_tz})" if t_tz else "")
    else:
        transit_display = transit_prov
    
    cats = horoscope.get("categories", {})
    overall = cats.get("overall", {})
    overall_score = overall.get("score", 80)
    career = cats.get("career", {})
    finance = cats.get("finance", {})
    love = cats.get("love", {})
    health = cats.get("health", {})
    
    lucky = horoscope.get("luckyInfo", {})
    lucky_nums = " - ".join([str(n) for n in (lucky.get("luckyNumbers") or lucky.get("numbers") or [9, 5, 8])[:3]])
    ausp_colors = lucky.get("auspiciousColors", {})
    work_col = (ausp_colors.get("work") or ["ทองคำ"])[0]
    wealth_col = (ausp_colors.get("wealth") or ["เขียวมรกต"])[0]
    avoid_col = (lucky.get("inauspiciousColors") or ["-"])[0]
    period_short = lucky.get("lotteryPeriodShort", "")
    
    date_str = horoscope.get("date", "")
    user_name = user.get("name", "ผู้ใช้")
    pb_meta = get_postback_meta(user)
    gauge_color = "#F59E0B" if overall_score >= 85 else ("#8B5CF6" if overall_score >= 70 else "#EC4899")

    return {
        "type": "flex",
        "altText": f"🌟 ดูดวงรายวัน: ลัคนา{asc_name} (พลังดวง {overall_score}%)",
        "contents": {
            "type": "bubble",
            "size": "mega",
            "header": {
                "type": "box",
                "layout": "vertical",
                "backgroundColor": "#FFF4D9",
                "paddingAll": "18px",
                "contents": [
                    {
                        "type": "box",
                        "layout": "horizontal",
                        "alignItems": "center",
                        "contents": [
                            {"type": "text", "text": "🌟 ดูดวงรายวัน ✨", "weight": "bold", "color": "#B45309", "size": "md", "flex": 1},
                            {"type": "text", "text": date_str, "color": "#92400E", "size": "xs", "align": "end", "flex": 0}
                        ]
                    },
                    {
                        "type": "text",
                        "text": f"คุณ {user_name} • ลัคนาราศี{asc_name} • {transit_display}",
                        "color": "#6B5B7B",
                        "size": "xs",
                        "margin": "xs",
                        "wrap": True
                    }
                ]
            },
            "body": {
                "type": "box",
                "layout": "vertical",
                "backgroundColor": "#FFFFFF",
                "paddingAll": "16px",
                "spacing": "md",
                "contents": [
                    # 1. Soft Butter Cream Score Card
                    {
                        "type": "box",
                        "layout": "vertical",
                        "backgroundColor": "#FFFBF2",
                        "borderColor": "#FDE68A",
                        "borderWidth": "1.5px",
                        "cornerRadius": "16px",
                        "paddingAll": "14px",
                        "contents": [
                            {
                                "type": "box",
                                "layout": "horizontal",
                                "alignItems": "center",
                                "contents": [
                                    {"type": "text", "text": "✨ พลังดวงวันนี้", "size": "sm", "color": "#3D2C4E", "weight": "bold", "flex": 1},
                                    {"type": "text", "text": f"{overall_score}%", "size": "xxl", "color": gauge_color, "weight": "bold", "align": "end"}
                                ]
                            },
                            {
                                "type": "box",
                                "layout": "vertical",
                                "margin": "sm",
                                "contents": [
                                    make_progress_bar(overall_score, fill_color=gauge_color, bg_color="#FEF3C7", height="8px")
                                ]
                            },
                            {
                                "type": "text",
                                "text": overall.get("theme", "จังหวะดวงเปิดกว้าง มีเกณฑ์ก้าวหน้าราบรื่น"),
                                "size": "xs",
                                "color": "#4A3B5C",
                                "wrap": True,
                                "margin": "md"
                            }
                        ]
                    },
                    # 2. Cute 4-Pillar Pastel Sticker Grid (Tap any box for full details)
                    {
                        "type": "box",
                        "layout": "vertical",
                        "spacing": "sm",
                        "contents": [
                            {"type": "text", "text": "🎀 สรุป 4 ด้าน (แตะอ่านเจาะลึกได้เลย)", "size": "xs", "color": "#7C6F8C", "weight": "bold"},
                            {
                                "type": "box",
                                "layout": "horizontal",
                                "spacing": "sm",
                                "contents": [
                                    {
                                        "type": "box",
                                        "layout": "vertical",
                                        "backgroundColor": "#EFF6FF",
                                        "borderColor": "#BFDBFE",
                                        "borderWidth": "1px",
                                        "cornerRadius": "14px",
                                        "paddingAll": "10px",
                                        "flex": 1,
                                        "action": {
                                            "type": "postback",
                                            "label": "การงาน",
                                            "data": f"action=category_career{pb_meta}",
                                            "displayText": "การงาน"
                                        },
                                        "contents": [
                                            {"type": "text", "text": f"💼 งาน {career.get('score', 80)}%", "size": "xs", "color": "#0369A1", "weight": "bold"},
                                            {"type": "text", "text": career.get("summary", "งานก้าวหน้า"), "size": "xxs", "color": "#475569", "wrap": True, "maxLines": 2, "margin": "xs"}
                                        ]
                                    },
                                    {
                                        "type": "box",
                                        "layout": "vertical",
                                        "backgroundColor": "#FFFBEB",
                                        "borderColor": "#FDE68A",
                                        "borderWidth": "1px",
                                        "cornerRadius": "14px",
                                        "paddingAll": "10px",
                                        "flex": 1,
                                        "action": {
                                            "type": "postback",
                                            "label": "การเงิน",
                                            "data": f"action=category_finance{pb_meta}",
                                            "displayText": "การเงิน"
                                        },
                                        "contents": [
                                            {"type": "text", "text": f"💰 เงิน {finance.get('score', 80)}%", "size": "xs", "color": "#B45309", "weight": "bold"},
                                            {"type": "text", "text": finance.get("summary", "เงินคล่องตัว"), "size": "xxs", "color": "#475569", "wrap": True, "maxLines": 2, "margin": "xs"}
                                        ]
                                    }
                                ]
                            },
                            {
                                "type": "box",
                                "layout": "horizontal",
                                "spacing": "sm",
                                "contents": [
                                    {
                                        "type": "box",
                                        "layout": "vertical",
                                        "backgroundColor": "#FDF2F8",
                                        "borderColor": "#FBCFE8",
                                        "borderWidth": "1px",
                                        "cornerRadius": "14px",
                                        "paddingAll": "10px",
                                        "flex": 1,
                                        "action": {
                                            "type": "postback",
                                            "label": "ความรัก",
                                            "data": f"action=category_love{pb_meta}",
                                            "displayText": "ความรัก"
                                        },
                                        "contents": [
                                            {"type": "text", "text": f"❤️ รัก {love.get('score', 80)}%", "size": "xs", "color": "#BE185D", "weight": "bold"},
                                            {"type": "text", "text": love.get("summary", "เสน่ห์เมตตา"), "size": "xxs", "color": "#475569", "wrap": True, "maxLines": 2, "margin": "xs"}
                                        ]
                                    },
                                    {
                                        "type": "box",
                                        "layout": "vertical",
                                        "backgroundColor": "#ECFDF5",
                                        "borderColor": "#A7F3D0",
                                        "borderWidth": "1px",
                                        "cornerRadius": "14px",
                                        "paddingAll": "10px",
                                        "flex": 1,
                                        "action": {
                                            "type": "postback",
                                            "label": "สุขภาพ",
                                            "data": f"action=category_health{pb_meta}",
                                            "displayText": "สุขภาพ"
                                        },
                                        "contents": [
                                            {"type": "text", "text": f"🩺 กาย {health.get('score', 80)}%", "size": "xs", "color": "#047857", "weight": "bold"},
                                            {"type": "text", "text": health.get("summary", "พลังชีวาสดใส"), "size": "xxs", "color": "#475569", "wrap": True, "maxLines": 2, "margin": "xs"}
                                        ]
                                    }
                                ]
                            }
                        ]
                    },
                    # 3. Pastel Instant Glance: Shirt Color + Lucky Numbers
                    {
                        "type": "box",
                        "layout": "vertical",
                        "backgroundColor": "#F8F5FF",
                        "borderColor": "#E9D5FF",
                        "borderWidth": "1px",
                        "cornerRadius": "14px",
                        "paddingAll": "12px",
                        "spacing": "xs",
                        "contents": [
                            {
                                "type": "box",
                                "layout": "horizontal",
                                "action": {
                                    "type": "postback" if pb_meta else "message",
                                    "label": "สีเสื้อมงคล",
                                    "data": f"action=lucky_colors{pb_meta}" if pb_meta else "สีเสื้อมงคล",
                                    "displayText": "สีเสื้อมงคล"
                                },
                                "contents": [
                                    {"type": "text", "text": f"👕 สีมงคล: {work_col} / {wealth_col}", "size": "xs", "color": "#3D2C4E", "wrap": True, "flex": 1},
                                    {"type": "text", "text": "ดูสี ›", "size": "xs", "color": "#7C3AED", "weight": "bold", "align": "end", "flex": 0}
                                ]
                            },
                            {"type": "text", "text": f"⛔ เลี่ยง: {avoid_col}", "size": "xxs", "color": "#E11D48"},
                            {"type": "separator", "color": "#EDE9FE", "margin": "xs"},
                            {
                                "type": "box",
                                "layout": "horizontal",
                                "margin": "xs",
                                "action": {
                                    "type": "postback" if pb_meta else "message",
                                    "label": "ขอเลขเด็ด",
                                    "data": f"action=lucky_numbers{pb_meta}" if pb_meta else "ขอเลขเด็ด",
                                    "displayText": "ขอเลขเด็ด"
                                },
                                "contents": [
                                    {"type": "text", "text": f"🎰 เลขเด็ด {period_short}: {lucky_nums}", "size": "xs", "color": "#047857", "weight": "bold", "flex": 1},
                                    {"type": "text", "text": "ดูเลข ›", "size": "xs", "color": "#059669", "weight": "bold", "align": "end", "flex": 0}
                                ]
                            }
                        ]
                    }
                ]
            },
            "footer": {
                "type": "box",
                "layout": "vertical",
                "backgroundColor": "#FFFBF7",
                "paddingAll": "14px",
                "spacing": "sm",
                "contents": [
                    {
                        "type": "box",
                        "layout": "horizontal",
                        "spacing": "sm",
                        "contents": [
                            {
                                "type": "button",
                                "style": "primary",
                                "color": "#8B5CF6",
                                "height": "sm",
                                "action": {
                                    "type": "postback" if pb_meta else "message",
                                    "label": "👕 สีเสื้อมงคล",
                                    "data": f"action=lucky_colors{pb_meta}" if pb_meta else "สีเสื้อมงคล",
                                    "displayText": "สีเสื้อมงคล"
                                },
                                "flex": 1
                            },
                            {
                                "type": "button",
                                "style": "primary",
                                "color": "#10B981",
                                "height": "sm",
                                "action": {
                                    "type": "postback" if pb_meta else "message",
                                    "label": "🎰 ขอเลขเด็ด",
                                    "data": f"action=lucky_numbers{pb_meta}" if pb_meta else "ขอเลขเด็ด",
                                    "displayText": "ขอเลขเด็ด"
                                },
                                "flex": 1
                            }
                        ]
                    },
                    {
                        "type": "box",
                        "layout": "horizontal",
                        "spacing": "sm",
                        "contents": [
                            {
                                "type": "button",
                                "style": "secondary",
                                "color": "#FCE7F3",
                                "height": "sm",
                                "action": {
                                    "type": "postback",
                                    "label": "🔮 หมวดอื่น ๆ",
                                    "data": f"action=select_category{pb_meta}",
                                    "displayText": "เลือกหมวดอยากจะดูหมวดไหน"
                                },
                                "flex": 1
                            },
                            {
                                "type": "button",
                                "style": "secondary",
                                "color": "#E0F2FE",
                                "height": "sm",
                                "action": {
                                    "type": "uri",
                                    "label": "🌐 เปิดบนเว็บ",
                                    "uri": make_liff_url(f"{web_url}/", user) if user else f"{web_url}/"
                                },
                                "flex": 1
                            }
                        ]
                    },
                    {
                        "type": "box",
                        "layout": "horizontal",
                        "spacing": "sm",
                        "contents": [
                            {
                                "type": "button",
                                "style": "link",
                                "height": "sm",
                                "color": "#7C6F8C",
                                "action": {
                                    "type": "uri",
                                    "label": "⚙️ แก้ไขวันเกิด",
                                    "uri": make_liff_url(liff_url, user)
                                },
                                "flex": 1
                            },
                            {
                                "type": "button",
                                "style": "link",
                                "height": "sm",
                                "color": "#7C6F8C",
                                "action": {
                                    "type": "postback",
                                    "label": "📍 เปลี่ยนที่จร",
                                    "data": f"action=change_transit{pb_meta}",
                                    "displayText": "เปลี่ยนสถานที่จร"
                                },
                                "flex": 1
                            }
                        ]
                    }
                ]
            }
        },
        "quickReply": get_category_quick_reply()
    }

def build_stats_flex(user: dict, horoscope: dict, days_history: list = None) -> dict:
    """Build the Gamified Personal Astro Stats & 7-Day Luck Wave Flex Card."""
    try:
        from user_store import get_rank_title
        from thai_astrology import get_horoscope
    except ImportError:
        from api.user_store import get_rank_title
        from api.thai_astrology import get_horoscope
    import datetime

    user_name = user.get("name", "ผู้ใช้")
    check_count = user.get("check_count", 1)
    streak = user.get("streak", 1)
    rank = get_rank_title(check_count, streak)
    
    # Calculate 7-day luck history if not provided
    if not days_history:
        now_th = datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=7)
        thai_days = ["จันทร์", "อังคาร", "พุธ", "พฤหัสบดี", "ศุกร์", "เสาร์", "อาทิตย์"]
        thai_months = ["", "ม.ค.", "ก.พ.", "มี.ค.", "เม.ย.", "พ.ค.", "มิ.ย.", "ก.ค.", "ส.ค.", "ก.ย.", "ต.ค.", "พ.ย.", "ธ.ค."]
        days_history = []
        for offset in range(-4, 3):
            d = now_th + datetime.timedelta(days=offset)
            d_str = d.strftime("%Y-%m-%d")
            day_name = thai_days[d.weekday()]
            label = f"{day_name[:2]} {d.day} {thai_months[d.month]}"
            try:
                h_day = get_horoscope(user, d_str)
                sc = h_day.get("categories", {}).get("overall", {}).get("score", 78)
            except Exception:
                sc = 80
            days_history.append({
                "date": d_str,
                "label": label,
                "score": sc,
                "is_today": (offset == 0)
            })

    best_day = max(days_history, key=lambda x: x["score"])
    avg_score = round(sum(d["score"] for d in days_history) / len(days_history))
    
    # Build visual progress bar rows for the 7 days
    day_rows = []
    for d in days_history:
        is_today = d.get("is_today", False)
        is_best = (d["date"] == best_day["date"])
        sc = d["score"]
        bar_color = "#fbbf24" if sc >= 85 else ("#38bdf8" if sc >= 75 else "#a78bfa")
        
        status_tag = " 🏆 (สูงสุด)" if is_best else (" ✨ (วันนี้)" if is_today else "")
        day_rows.append({
            "type": "box",
            "layout": "vertical",
            "margin": "xs",
            "backgroundColor": "#172554" if is_today else "#0a0f24",
            "borderColor": "#3b82f6" if is_today else "#1e293b",
            "borderWidth": "1px",
            "cornerRadius": "8px",
            "paddingAll": "8px",
            "contents": [
                {
                    "type": "box",
                    "layout": "horizontal",
                    "contents": [
                        {"type": "text", "text": f"{d['label']}{status_tag}", "size": "xxs", "color": "#fef08a" if is_today else "#e2e8f0", "weight": "bold" if (is_today or is_best) else "regular", "flex": 3},
                        {"type": "text", "text": f"{sc}%", "size": "xxs", "color": bar_color, "weight": "bold", "align": "end", "flex": 1}
                    ]
                },
                {
                    "type": "box",
                    "layout": "vertical",
                    "margin": "xs",
                    "contents": [
                        make_progress_bar(sc, fill_color=bar_color, bg_color="#1e293b", height="6px")
                    ]
                }
            ]
        })

    # Stateless postback metadata preserving stats
    pb_meta = get_postback_meta(user)

    return {
        "type": "flex",
        "altText": f"📊 แดชบอร์ดสถิติดวงชะตา: คุณ {user_name} ({rank['title']})",
        "contents": {
            "type": "bubble",
            "size": "mega",
            "hero": {
                "type": "image",
                "url": "https://plb-horoscope.vercel.app/bear_explorer.jpg",
                "size": "full",
                "aspectRatio": "20:13",
                "aspectMode": "cover"
            },
            "header": {
                "type": "box",
                "layout": "vertical",
                "backgroundColor": "#030712",
                "paddingAll": "18px",
                "contents": [
                    {
                        "type": "box",
                        "layout": "horizontal",
                        "contents": [
                            {"type": "text", "text": "📊 แดชบอร์ดสถิติดวงชะตา", "weight": "bold", "color": "#fbbf24", "size": "sm", "flex": 1},
                            {"type": "text", "text": "PLB โหราศาสตร์", "color": "#94a3b8", "size": "xxs", "align": "end"}
                        ]
                    },
                    {"type": "text", "text": f"บันทึกประวัติและความเฮงของคุณ {user_name} ✨", "color": "#e2e8f0", "size": "xs", "margin": "xs"}
                ]
            },
            "body": {
                "type": "box",
                "layout": "vertical",
                "backgroundColor": "#070b19",
                "paddingAll": "16px",
                "contents": [
                    # Rank & Streak Trophy Card
                    {
                        "type": "box",
                        "layout": "vertical",
                        "backgroundColor": "#0f172a",
                        "borderColor": "#ca8a04",
                        "borderWidth": "1px",
                        "cornerRadius": "12px",
                        "paddingAll": "14px",
                        "contents": [
                            {
                                "type": "box",
                                "layout": "horizontal",
                                "alignItems": "center",
                                "contents": [
                                    {"type": "text", "text": rank["title"], "size": "md", "color": rank["color"], "weight": "bold", "flex": 1},
                                    {
                                        "type": "box",
                                        "layout": "vertical",
                                        "backgroundColor": "#172554",
                                        "cornerRadius": "99px",
                                        "paddingStart": "8px",
                                        "paddingEnd": "8px",
                                        "paddingTop": "2px",
                                        "paddingBottom": "2px",
                                        "contents": [
                                            {"type": "text", "text": rank["badge"], "size": "xxs", "color": "#93c5fd", "weight": "bold"}
                                        ]
                                    }
                                ]
                            },
                            {
                                "type": "box",
                                "layout": "horizontal",
                                "margin": "sm",
                                "spacing": "sm",
                                "contents": [
                                    {
                                        "type": "box",
                                        "layout": "vertical",
                                        "backgroundColor": "#1e293b",
                                        "cornerRadius": "8px",
                                        "paddingAll": "8px",
                                        "flex": 1,
                                        "contents": [
                                            {"type": "text", "text": "💬 สนทนา & ตรวจดวง", "size": "xxs", "color": "#94a3b8"},
                                            {"type": "text", "text": f"{check_count} ครั้ง", "size": "sm", "color": "#fbbf24", "weight": "bold"}
                                        ]
                                    },
                                    {
                                        "type": "box",
                                        "layout": "vertical",
                                        "backgroundColor": "#1e293b",
                                        "cornerRadius": "8px",
                                        "paddingAll": "8px",
                                        "flex": 1,
                                        "contents": [
                                            {"type": "text", "text": "🔥 คุยต่อเนื่อง", "size": "xxs", "color": "#94a3b8"},
                                            {"type": "text", "text": f"{streak} วันติด", "size": "sm", "color": "#38bdf8", "weight": "bold"}
                                        ]
                                    },
                                    {
                                        "type": "box",
                                        "layout": "vertical",
                                        "backgroundColor": "#1e293b",
                                        "cornerRadius": "8px",
                                        "paddingAll": "8px",
                                        "flex": 1,
                                        "contents": [
                                            {"type": "text", "text": "📈 เฉลี่ยสัปดาห์นี้", "size": "xxs", "color": "#94a3b8"},
                                            {"type": "text", "text": f"{avg_score}%", "size": "sm", "color": "#86efac", "weight": "bold"}
                                        ]
                                    }
                                ]
                            },
                            {"type": "text", "text": rank["perk"], "size": "xxs", "color": "#cbd5e1", "wrap": True, "margin": "sm"}
                        ]
                    },
                    # 7-Day Planetary Wave Section
                    {
                        "type": "box",
                        "layout": "vertical",
                        "margin": "md",
                        "contents": [
                            {
                                "type": "box",
                                "layout": "horizontal",
                                "contents": [
                                    {"type": "text", "text": "📈 กราฟความเฮง 7 วัน (7-Day Luck Wave):", "size": "xxs", "color": "#fbbf24", "weight": "bold", "flex": 1},
                                    {"type": "text", "text": f"🏆 สูงสุด: {best_day['score']}%", "size": "xxs", "color": "#fef08a", "weight": "bold", "align": "end"}
                                ]
                            },
                            *day_rows
                        ]
                    },
                    # Motivational astro tip
                    {
                        "type": "box",
                        "layout": "vertical",
                        "margin": "md",
                        "backgroundColor": "#111827",
                        "borderColor": "#374151",
                        "borderWidth": "1px",
                        "cornerRadius": "10px",
                        "paddingAll": "10px",
                        "contents": [
                            {"type": "text", "text": "💡 เคล็ดลับการรักษาสถิติวาสนา:", "size": "xxs", "color": "#38bdf8", "weight": "bold"},
                            {"type": "text", "text": "การตรวจดวงทุกเช้าช่วยให้คุณตั้งรับและคว้าจังหวะโชคดีได้แม่นยำ เช็กต่อเนื่องทุกวันเพื่อสะสมแต้มวาสนาสู่ระดับมหาจักรพรรดิ์ครับ ✨", "size": "xxs", "color": "#cbd5e1", "wrap": True, "margin": "xs"}
                        ]
                    },
                    # Privacy Reassurance Badge
                    {
                        "type": "box",
                        "layout": "horizontal",
                        "margin": "md",
                        "alignItems": "center",
                        "justifyContent": "center",
                        "contents": [
                            {"type": "text", "text": "🛡️ เจ้าของแอปไม่บันทึกข้อมูลส่วนตัว • ข้อมูลอยู่บนเครื่องคุณ 100%", "size": "xxs", "color": "#64748b", "align": "center"}
                        ]
                    }
                ]
            },
            "footer": {
                "type": "box",
                "layout": "vertical",
                "backgroundColor": "#030712",
                "paddingAll": "12px",
                "spacing": "xs",
                "contents": [
                    {
                        "type": "button",
                        "style": "primary",
                        "color": "#d97706",
                        "height": "sm",
                        "action": {
                            "type": "postback",
                            "label": "🌟 ดูสรุปดวงประจำวัน",
                            "data": f"action=daily_summary{pb_meta}",
                            "displayText": "สรุปดวงประจำวัน"
                        }
                    },
                    {
                        "type": "box",
                        "layout": "horizontal",
                        "spacing": "xs",
                        "contents": [
                            {
                                "type": "button",
                                "style": "secondary",
                                "color": "#1e293b",
                                "height": "sm",
                                "action": {
                                    "type": "postback",
                                    "label": "🔮 เลือกหมวดดูดวง",
                                    "data": f"action=select_category{pb_meta}",
                                    "displayText": "เลือกหมวดอยากจะดูหมวดไหน"
                                },
                                "flex": 1
                            },
                            {
                                "type": "button",
                                "style": "secondary",
                                "color": "#065f46",
                                "height": "sm",
                                "action": {
                                    "type": "uri",
                                    "label": "👥 ชวนเพื่อนดูดวง",
                                    "uri": "https://line.me/R/nv/recommendOA/@374xcoto"
                                },
                                "flex": 1
                            }
                        ]
                    }
                ]
            }
        },
        "quickReply": {
            "items": [
                {"type": "action", "action": {"type": "message", "label": "🔮 เลือกหมวดดูดวง", "text": "เลือกหมวดอยากจะดูหมวดไหน"}},
                {"type": "action", "action": {"type": "message", "label": "🥠 เสี่ยงเซียมซี", "text": "เซียมซี"}},
                {"type": "action", "action": {"type": "message", "label": "🌟 สรุปดวงวันนี้", "text": "สรุปดวงประจำวัน"}},
                {"type": "action", "action": {"type": "message", "label": "🎰 ขอเลขเด็ด", "text": "ขอเลขเด็ด"}},
                {"type": "action", "action": {"type": "message", "label": "👕 สีเสื้อมงคล", "text": "สีเสื้อมงคล"}}
            ]
        }
    }

def build_monthly_forecast_flex(user: dict, forecast_28: dict, liff_url: str = "", web_url: str = "https://plb-horoscope.vercel.app") -> dict:
    """Build a specialized luxury Flex card for 28-day monthly horoscope & auspicious action days."""
    web_url = web_url or "https://plb-horoscope.vercel.app"
    liff_url = liff_url or f"{web_url}#monthly"
    user_name = user.get("name", "ผู้ใช้")
    asc_name = forecast_28.get("ascendant", "สิงห์")
    avg_score = forecast_28.get("averageScore", 75)
    date_range = forecast_28.get("dateRangeLabel", "")
    peak_day = forecast_28.get("peakDay", {})
    lowest_day = forecast_28.get("lowestDay", {})
    golden_days = forecast_28.get("goldenDays", [])[:3]
    caution_days = forecast_28.get("cautionDays", [])[:3]
    weeks = forecast_28.get("weeks", [])

    # 4 Weeks progress bar contents
    week_rows = []
    for w in weeks:
        w_sc = w.get("avgScore", 75)
        bar_color = "#fbbf24" if w_sc >= 80 else ("#38bdf8" if w_sc >= 74 else "#a78bfa")
        week_rows.append({
            "type": "box",
            "layout": "vertical",
            "margin": "xs",
            "contents": [
                {
                    "type": "box",
                    "layout": "horizontal",
                    "contents": [
                        {"type": "text", "text": w.get("label", ""), "size": "xxs", "color": "#cbd5e1", "flex": 3},
                        {"type": "text", "text": f"{w_sc}%", "size": "xxs", "color": bar_color, "weight": "bold", "align": "end", "flex": 1}
                    ]
                },
                {
                    "type": "box",
                    "layout": "vertical",
                    "margin": "xs",
                    "contents": [
                        make_progress_bar(w_sc, fill_color=bar_color, bg_color="#1e293b", height="5px")
                    ]
                }
            ]
        })

    # Golden days box contents
    golden_items = []
    for g in golden_days:
        golden_items.append({
            "type": "box",
            "layout": "vertical",
            "margin": "xs",
            "backgroundColor": "#0d2818",
            "borderColor": "#10b981",
            "borderWidth": "1px",
            "cornerRadius": "8px",
            "paddingAll": "8px",
            "contents": [
                {
                    "type": "box",
                    "layout": "horizontal",
                    "contents": [
                        {"type": "text", "text": f"🌟 {g.get('shortLabel', '')} ({g.get('weekday', '')})", "size": "xs", "weight": "bold", "color": "#86efac", "flex": 3},
                        {"type": "text", "text": f"{g.get('score', 80)}%", "size": "xs", "weight": "bold", "color": "#fbbf24", "align": "end", "flex": 1}
                    ]
                },
                {"type": "text", "text": f"• {g.get('actionAdvice', 'เหมาะทำการใหญ่')}", "size": "xxs", "color": "#f0fdf4", "wrap": True, "margin": "xs"}
            ]
        })

    # Caution days box contents
    caution_items = []
    for c in caution_days:
        caution_items.append({
            "type": "box",
            "layout": "vertical",
            "margin": "xs",
            "backgroundColor": "#2a0808",
            "borderColor": "#ef4444",
            "borderWidth": "1px",
            "cornerRadius": "8px",
            "paddingAll": "8px",
            "contents": [
                {
                    "type": "box",
                    "layout": "horizontal",
                    "contents": [
                        {"type": "text", "text": f"⚠️ {c.get('shortLabel', '')} ({c.get('weekday', '')})", "size": "xs", "weight": "bold", "color": "#fca5a5", "flex": 3},
                        {"type": "text", "text": f"{c.get('score', 65)}%", "size": "xs", "weight": "bold", "color": "#f87171", "align": "end", "flex": 1}
                    ]
                },
                {"type": "text", "text": f"• {c.get('actionAdvice', 'ควรระวังรอบคอบ')}", "size": "xxs", "color": "#fef2f2", "wrap": True, "margin": "xs"}
            ]
        })

    return {
        "type": "flex",
        "altText": f"🗓️ สรุปดวงรายเดือน 28 วันข้างหน้า: คุณ {user_name} (คะแนนเฉลี่ย {avg_score}%) ✨",
        "contents": {
            "type": "bubble",
            "size": "mega",
            "hero": {
                "type": "image",
                "url": f"{web_url}/bear_monthly.jpg",
                "size": "full",
                "aspectRatio": "20:13",
                "aspectMode": "cover"
            },
            "header": {
                "type": "box",
                "layout": "vertical",
                "backgroundColor": "#080b16",
                "paddingAll": "16px",
                "contents": [
                    {
                        "type": "box",
                        "layout": "horizontal",
                        "contents": [
                            {"type": "text", "text": "🗓️ สรุปดวง 28 วันข้างหน้า ✨", "weight": "bold", "color": "#fbbf24", "size": "md", "flex": 1},
                            {"type": "text", "text": "วางแผนชีวิตมงคล", "color": "#94a3b8", "size": "xxs", "align": "end"}
                        ]
                    },
                    {"type": "text", "text": f"คุณ {user_name} • ลัคนาราศี{asc_name} • {date_range}", "color": "#cbd5e1", "size": "xs", "margin": "xs"}
                ]
            },
            "body": {
                "type": "box",
                "layout": "vertical",
                "backgroundColor": "#0f172a",
                "paddingAll": "16px",
                "contents": [
                    # KPI Badges Box
                    {
                        "type": "box",
                        "layout": "horizontal",
                        "backgroundColor": "#1e293b",
                        "cornerRadius": "12px",
                        "paddingAll": "10px",
                        "contents": [
                            {
                                "type": "box",
                                "layout": "vertical",
                                "contents": [
                                    {"type": "text", "text": "คะแนนเฉลี่ย", "size": "xxs", "color": "#94a3b8", "align": "center"},
                                    {"type": "text", "text": f"{avg_score}%", "size": "md", "weight": "bold", "color": "#38bdf8", "align": "center"}
                                ]
                            },
                            {
                                "type": "box",
                                "layout": "vertical",
                                "contents": [
                                    {"type": "text", "text": "🌟 พีคสุด", "size": "xxs", "color": "#94a3b8", "align": "center"},
                                    {"type": "text", "text": f"{peak_day.get('shortLabel', '')}", "size": "sm", "weight": "bold", "color": "#fbbf24", "align": "center"}
                                ]
                            },
                            {
                                "type": "box",
                                "layout": "vertical",
                                "contents": [
                                    {"type": "text", "text": "⚠️ ควรระวัง", "size": "xxs", "color": "#94a3b8", "align": "center"},
                                    {"type": "text", "text": f"{lowest_day.get('shortLabel', '')}", "size": "sm", "weight": "bold", "color": "#f87171", "align": "center"}
                                ]
                            }
                        ]
                    },
                    # 4 Weeks Phase
                    {
                        "type": "box",
                        "layout": "vertical",
                        "margin": "md",
                        "contents": [
                            {"type": "text", "text": "📊 แนวโน้มดวงชะตา 4 สัปดาห์:", "weight": "bold", "size": "xs", "color": "#f8fafc"},
                            *week_rows
                        ]
                    },
                    # Golden Days
                    {
                        "type": "box",
                        "layout": "vertical",
                        "margin": "md",
                        "contents": [
                            {"type": "text", "text": "🌟 วันมงคลฤกษ์ดี • เหมาะทำการใหญ่:", "weight": "bold", "size": "xs", "color": "#34d399"},
                            *golden_items
                        ]
                    },
                    # Caution Days
                    {
                        "type": "box",
                        "layout": "vertical",
                        "margin": "md",
                        "contents": [
                            {"type": "text", "text": "⚠️ วันควรระวัง • งดทำการใหญ่และมีสติ:", "weight": "bold", "size": "xs", "color": "#f87171"},
                            *caution_items
                        ]
                    }
                ]
            },
            "footer": {
                "type": "box",
                "layout": "vertical",
                "backgroundColor": "#080b16",
                "paddingAll": "12px",
                "spacing": "sm",
                "contents": [
                    {
                        "type": "button",
                        "style": "primary",
                        "color": "#f59e0b",
                        "action": {
                            "type": "uri",
                            "label": "📊 ดูดวงละเอียดบนเว็บ (กราฟ 28 วัน)",
                            "uri": make_liff_url(f"{web_url}/", user, extra_query="#monthly") if user else f"{web_url}/#monthly"
                        }
                    },
                    {
                        "type": "button",
                        "style": "secondary",
                        "color": "#1e293b",
                        "action": {
                            "type": "message",
                            "label": "🌟 ดูดวงสรุปวันนี้",
                            "text": "สรุปดวงวันนี้"
                        }
                    }
                ]
            }
        },
        "quickReply": {
            "items": [
                {"type": "action", "action": {"type": "message", "label": "🌟 ดูดวงวันนี้", "text": "สรุปดวงประจำวัน"}},
                {"type": "action", "action": {"type": "message", "label": "🔮 เลือกหมวดดวง", "text": "เลือกหมวดอยากจะดูหมวดไหน"}},
                {"type": "action", "action": {"type": "message", "label": "🥠 เสี่ยงเซียมซี", "text": "เซียมซี"}},
                {"type": "action", "action": {"type": "uri", "label": "🌐 ดูละเอียดบนเว็บ", "uri": make_liff_url(f"{web_url}/", user, extra_query="#monthly") if user else f"{web_url}/#monthly"}},
                {"type": "action", "action": {"type": "message", "label": "👥 ชวนเพื่อนมู", "text": "ชวนเพื่อน"}}
            ]
        }
    }

def build_category_menu_flex(web_url: str = "https://plb-horoscope.vercel.app", user: dict = None) -> dict:
    """Build a cute Canva-pastel menu card putting the Top 3 popular features right at the top."""
    web_url = web_url or "https://plb-horoscope.vercel.app"
    pb_meta = get_postback_meta(user) if user else ""
    return {
        "type": "flex",
        "altText": "🎀 เมนูดูดวง PLB (ดูดวงรายวัน • สีเสื้อมงคล • ขอเลขเด็ด)",
        "contents": {
            "type": "bubble",
            "size": "mega",
            "header": {
                "type": "box",
                "layout": "vertical",
                "backgroundColor": "#F3ECFF",
                "paddingAll": "18px",
                "contents": [
                    {"type": "text", "text": "🎀 เมนูดูดวง PLB โหราศาสตร์", "weight": "bold", "color": "#6D28D9", "size": "md"},
                    {"type": "text", "text": "แตะเลือกเรื่องที่อยากเช็กได้เลยน้าา ✨", "color": "#6B5B7B", "size": "xs", "margin": "xs"}
                ]
            },
            "body": {
                "type": "box",
                "layout": "vertical",
                "backgroundColor": "#FFFFFF",
                "paddingAll": "16px",
                "spacing": "sm",
                "contents": [
                    {"type": "text", "text": "✨ เมนูยอดนิยม (ใช้บ่อยที่สุด)", "size": "xs", "color": "#B45309", "weight": "bold"},
                    {
                        "type": "button",
                        "style": "primary",
                        "color": "#F59E0B",
                        "height": "sm",
                        "action": {
                            "type": "postback" if pb_meta else "message",
                            "label": "🌟 ดูดวงรายวัน (ภาพรวม 4 ด้าน)",
                            "data": f"action=daily_summary{pb_meta}" if pb_meta else "สรุปดวงประจำวัน",
                            "displayText": "ดูดวงรายวัน"
                        }
                    },
                    {
                        "type": "box",
                        "layout": "horizontal",
                        "spacing": "sm",
                        "contents": [
                            {
                                "type": "button",
                                "style": "primary",
                                "color": "#8B5CF6",
                                "height": "sm",
                                "action": {
                                    "type": "postback" if pb_meta else "message",
                                    "label": "👕 สีเสื้อมงคล",
                                    "data": f"action=lucky_colors{pb_meta}" if pb_meta else "สีเสื้อมงคล",
                                    "displayText": "สีเสื้อมงคล"
                                },
                                "flex": 1
                            },
                            {
                                "type": "button",
                                "style": "primary",
                                "color": "#10B981",
                                "height": "sm",
                                "action": {
                                    "type": "postback" if pb_meta else "message",
                                    "label": "🎰 ขอเลขเด็ด",
                                    "data": f"action=lucky_numbers{pb_meta}" if pb_meta else "ขอเลขเด็ด",
                                    "displayText": "ขอเลขเด็ด"
                                },
                                "flex": 1
                            }
                        ]
                    },
                    {"type": "separator", "color": "#F3E8FF", "margin": "md"},
                    {"type": "text", "text": "☁️ หมวดเจาะลึกและฟีเจอร์อื่น ๆ", "size": "xs", "color": "#7C6F8C", "weight": "bold", "margin": "sm"},
                    {
                        "type": "box",
                        "layout": "horizontal",
                        "spacing": "sm",
                        "contents": [
                            {
                                "type": "button",
                                "style": "secondary",
                                "color": "#EFF6FF",
                                "height": "sm",
                                "action": {
                                    "type": "postback" if pb_meta else "message",
                                    "label": "💼 การงาน",
                                    "data": f"action=category&cat=career{pb_meta}" if pb_meta else "การงาน",
                                    "displayText": "การงาน"
                                },
                                "flex": 1
                            },
                            {
                                "type": "button",
                                "style": "secondary",
                                "color": "#FEF3C7",
                                "height": "sm",
                                "action": {
                                    "type": "postback" if pb_meta else "message",
                                    "label": "💰 การเงิน",
                                    "data": f"action=category&cat=finance{pb_meta}" if pb_meta else "การเงิน",
                                    "displayText": "การเงิน"
                                },
                                "flex": 1
                            }
                        ]
                    },
                    {
                        "type": "box",
                        "layout": "horizontal",
                        "spacing": "sm",
                        "contents": [
                            {
                                "type": "button",
                                "style": "secondary",
                                "color": "#FCE7F3",
                                "height": "sm",
                                "action": {
                                    "type": "postback" if pb_meta else "message",
                                    "label": "❤️ ความรัก",
                                    "data": f"action=category&cat=love{pb_meta}" if pb_meta else "ความรัก",
                                    "displayText": "ความรัก"
                                },
                                "flex": 1
                            },
                            {
                                "type": "button",
                                "style": "secondary",
                                "color": "#ECFDF5",
                                "height": "sm",
                                "action": {
                                    "type": "postback" if pb_meta else "message",
                                    "label": "🩺 สุขภาพ",
                                    "data": f"action=category&cat=health{pb_meta}" if pb_meta else "สุขภาพ",
                                    "displayText": "สุขภาพ"
                                },
                                "flex": 1
                            }
                        ]
                    },
                    {
                        "type": "box",
                        "layout": "horizontal",
                        "spacing": "sm",
                        "contents": [
                            {
                                "type": "button",
                                "style": "secondary",
                                "color": "#FDF2F8",
                                "height": "sm",
                                "action": {
                                    "type": "postback" if pb_meta else "message",
                                    "label": "💖 ดวงสมพงษ์",
                                    "data": f"action=synastry{pb_meta}" if pb_meta else "ดวงสมพงษ์",
                                    "displayText": "ดวงสมพงษ์"
                                },
                                "flex": 1
                            },
                            {
                                "type": "button",
                                "style": "secondary",
                                "color": "#E0F2FE",
                                "height": "sm",
                                "action": {
                                    "type": "postback" if pb_meta else "message",
                                    "label": "🗓️ ดวง 28 วัน",
                                    "data": f"action=monthly_forecast{pb_meta}" if pb_meta else "ดวงรายเดือน",
                                    "displayText": "ดวงรายเดือน"
                                },
                                "flex": 1
                            }
                        ]
                    },
                    {
                        "type": "box",
                        "layout": "horizontal",
                        "spacing": "sm",
                        "contents": [
                            {
                                "type": "button",
                                "style": "secondary",
                                "color": "#FFF1F2",
                                "height": "sm",
                                "action": {
                                    "type": "postback" if pb_meta else "message",
                                    "label": "🥠 เซียมซี 99 ใบ",
                                    "data": f"action=siamsee{pb_meta}" if pb_meta else "เซียมซี",
                                    "displayText": "เซียมซี"
                                },
                                "flex": 1
                            },
                            {
                                "type": "button",
                                "style": "secondary",
                                "color": "#F3E8FF",
                                "height": "sm",
                                "action": {
                                    "type": "postback" if pb_meta else "message",
                                    "label": "📊 สถิติดวง",
                                    "data": f"action=stats{pb_meta}" if pb_meta else "สถิติ",
                                    "displayText": "สถิติ"
                                },
                                "flex": 1
                            }
                        ]
                    }
                ]
            },
            "footer": {
                "type": "box",
                "layout": "horizontal",
                "backgroundColor": "#FFFBF7",
                "paddingAll": "12px",
                "spacing": "sm",
                "contents": [
                    {
                        "type": "button",
                        "style": "link",
                        "color": "#7C6F8C",
                        "height": "sm",
                        "action": {
                            "type": "message",
                            "label": "📍 เปลี่ยนที่จร",
                            "text": "เปลี่ยนสถานที่จร"
                        },
                        "flex": 1
                    },
                    {
                        "type": "button",
                        "style": "link",
                        "color": "#7C3AED",
                        "height": "sm",
                        "action": {
                            "type": "uri",
                            "label": "🌐 เปิดบนเว็บ",
                            "uri": make_liff_url(f"{web_url}/", user) if user else f"{web_url}/"
                        },
                        "flex": 1
                    }
                ]
            }
        },
        "quickReply": get_category_quick_reply()
    }

def build_category_flex(category_key: str, category_data: dict, asc_name: str, date_str: str, user: dict = None) -> dict:
    """Build a cute Canva-pastel single-category horoscope flex card."""
    pb_meta = get_postback_meta(user) if user else ""
    CAT_THEMES = {
        "career": ("💼 การงาน & ธุรกิจ", "#EFF6FF", "#0369A1", "#38BDF8", "#BFDBFE"),
        "finance": ("💰 การเงิน & โชคลาภ", "#FFFBEB", "#B45309", "#F59E0B", "#FDE68A"),
        "love": ("❤️ ความรัก & เสน่ห์", "#FDF2F8", "#BE185D", "#EC4899", "#FBCFE8"),
        "health": ("🩺 สุขภาพ & ดูแลกายใจ", "#ECFDF5", "#047857", "#10B981", "#A7F3D0"),
        "zodiac": ("☸ ผังจักรราศี 12 ช่อง", "#F3ECFF", "#6D28D9", "#8B5CF6", "#DDD6FE")
    }
    title, header_bg, title_color, accent_color, soft_border = CAT_THEMES.get(
        category_key, ("🔮 คำทำนายดวงชะตา", "#FFF4D9", "#B45309", "#F59E0B", "#FDE68A")
    )

    score = int(category_data.get("score", 75))
    theme = category_data.get("statusLabel") or category_data.get("theme") or "จังหวะดวงเปิดในทิศทางที่ดี"
    summary = category_data.get("summary") or category_data.get("forecast") or "ดวงชะตาในหมวดนี้มีเกณฑ์เคลื่อนไหวที่ดีครับ"

    subsections = category_data.get("subsections", {})
    sub_boxes = []
    for sub_k, sub_v in subsections.items():
        sub_title = sub_v.get("title", "")
        sub_desc = sub_v.get("desc", "")
        if sub_title and sub_desc:
            sub_boxes.append({
                "type": "box",
                "layout": "vertical",
                "backgroundColor": "#FFFBF7",
                "borderColor": soft_border,
                "borderWidth": "1px",
                "cornerRadius": "12px",
                "paddingAll": "10px",
                "margin": "xs",
                "contents": [
                    {"type": "text", "text": sub_title, "weight": "bold", "size": "xs", "color": title_color},
                    {"type": "text", "text": sub_desc, "size": "xxs", "color": "#4A3B5C", "wrap": True, "margin": "xs"}
                ]
            })

    do_list = category_data.get("doList", [])
    dont_list = category_data.get("dontList", [])
    action_tips = []
    if do_list and do_list[0]:
        action_tips.append({"type": "text", "text": f"✓ แนะนำ: {do_list[0]}", "size": "xxs", "color": "#047857", "wrap": True, "margin": "xs"})
    if dont_list and dont_list[0]:
        action_tips.append({"type": "text", "text": f"✕ ระวัง: {dont_list[0]}", "size": "xxs", "color": "#BE123C", "wrap": True, "margin": "xs"})

    return {
        "type": "flex",
        "altText": f"{title} ({score}%) - ลัคนา{asc_name}",
        "contents": {
            "type": "bubble",
            "size": "mega",
            "header": {
                "type": "box",
                "layout": "vertical",
                "backgroundColor": header_bg,
                "paddingAll": "18px",
                "contents": [
                    {
                        "type": "box",
                        "layout": "horizontal",
                        "alignItems": "center",
                        "contents": [
                            {"type": "text", "text": title, "weight": "bold", "color": title_color, "size": "md", "flex": 1},
                            {"type": "text", "text": f"{score}%", "weight": "bold", "color": accent_color, "size": "xl", "align": "end", "flex": 0}
                        ]
                    },
                    {"type": "text", "text": f"ลัคนา{asc_name} • {date_str} • {theme}", "color": "#6B5B7B", "size": "xs", "margin": "xs", "wrap": True}
                ]
            },
            "body": {
                "type": "box",
                "layout": "vertical",
                "backgroundColor": "#FFFFFF",
                "paddingAll": "16px",
                "spacing": "sm",
                "contents": [
                    make_progress_bar(score, fill_color=accent_color, bg_color=header_bg, height="8px"),
                    {
                        "type": "box",
                        "layout": "vertical",
                        "backgroundColor": header_bg,
                        "cornerRadius": "14px",
                        "paddingAll": "12px",
                        "margin": "sm",
                        "contents": [
                            {"type": "text", "text": summary, "size": "xs", "color": "#3D2C4E", "wrap": True}
                        ]
                    },
                    *sub_boxes[:3],
                    *(
                        [{
                            "type": "box",
                            "layout": "vertical",
                            "backgroundColor": "#F8FAFC",
                            "cornerRadius": "12px",
                            "paddingAll": "10px",
                            "margin": "sm",
                            "contents": action_tips
                        }] if action_tips else []
                    )
                ]
            },
            "footer": {
                "type": "box",
                "layout": "vertical",
                "backgroundColor": "#FFFBF7",
                "paddingAll": "14px",
                "spacing": "sm",
                "contents": [
                    {
                        "type": "box",
                        "layout": "horizontal",
                        "spacing": "sm",
                        "contents": [
                            {
                                "type": "button",
                                "style": "primary",
                                "color": "#F59E0B",
                                "height": "sm",
                                "action": {
                                    "type": "postback" if pb_meta else "message",
                                    "label": "🌟 ดูดวงรายวัน",
                                    "data": f"action=daily_summary{pb_meta}" if pb_meta else "สรุปดวงประจำวัน",
                                    "displayText": "ดูดวงรายวัน"
                                },
                                "flex": 1
                            },
                            {
                                "type": "button",
                                "style": "secondary",
                                "color": "#F3E8FF",
                                "height": "sm",
                                "action": {
                                    "type": "postback" if pb_meta else "message",
                                    "label": "👕 สีเสื้อมงคล",
                                    "data": f"action=lucky_colors{pb_meta}" if pb_meta else "สีเสื้อมงคล",
                                    "displayText": "สีเสื้อมงคล"
                                },
                                "flex": 1
                            }
                        ]
                    }
                ]
            }
        },
        "quickReply": get_category_quick_reply()
    }

def build_feedback_flex(web_url: str = "https://plb-horoscope.vercel.app") -> dict:
    """Build the 5-star accuracy rating and comment card."""
    web_url = web_url or "https://plb-horoscope.vercel.app"
    return {
        "type": "flex",
        "altText": "⭐ ประเมินความแม่นยำดวงวันนี้ (Feedback)",
        "contents": {
            "type": "bubble",
            "size": "mega",
            "header": {
                "type": "box",
                "layout": "vertical",
                "backgroundColor": "#1a0f3c",
                "paddingAll": "16px",
                "contents": [
                    {"type": "text", "text": "⭐ ประเมินความแม่นยำดวงวันนี้", "weight": "bold", "color": "#c084fc", "size": "md"},
                    {"type": "text", "text": "PLB Feedback & Suggestion", "color": "#a855f7", "size": "xxs"}
                ]
            },
            "body": {
                "type": "box",
                "layout": "vertical",
                "backgroundColor": "#0d0620",
                "paddingAll": "16px",
                "contents": [
                    {"type": "text", "text": "คำทำนายวันนี้ตรงกับชีวิตของคุณแค่ไหนครับ? แตะเลือกระดับความแม่นยำได้เลย 👇", "size": "xs", "color": "#e9d5ff", "wrap": True},
                    {
                        "type": "box",
                        "layout": "vertical",
                        "margin": "md",
                        "spacing": "xs",
                        "contents": [
                            {
                                "type": "button",
                                "style": "secondary",
                                "color": "#2e1065",
                                "height": "sm",
                                "action": {
                                    "type": "postback",
                                    "label": "⭐⭐⭐⭐⭐ แม่นมาก ตรงเป๊ะ! 🎯",
                                    "data": "action=feedback_rate&stars=5",
                                    "displayText": "ให้คะแนนความแม่นยำ: 5 ดาว ⭐⭐⭐⭐⭐"
                                }
                            },
                            {
                                "type": "button",
                                "style": "secondary",
                                "color": "#2e1065",
                                "height": "sm",
                                "action": {
                                    "type": "postback",
                                    "label": "⭐⭐⭐⭐ แม่นดี ตรงหลายเรื่อง ✨",
                                    "data": "action=feedback_rate&stars=4",
                                    "displayText": "ให้คะแนนความแม่นยำ: 4 ดาว ⭐⭐⭐⭐"
                                }
                            },
                            {
                                "type": "button",
                                "style": "secondary",
                                "color": "#2e1065",
                                "height": "sm",
                                "action": {
                                    "type": "postback",
                                    "label": "⭐⭐⭐ ปานกลาง ตรงบางเรื่อง 🔮",
                                    "data": "action=feedback_rate&stars=3",
                                    "displayText": "ให้คะแนนความแม่นยำ: 3 ดาว ⭐⭐⭐"
                                }
                            },
                            {
                                "type": "button",
                                "style": "secondary",
                                "color": "#2e1065",
                                "height": "sm",
                                "action": {
                                    "type": "postback",
                                    "label": "⭐⭐ ค่อนข้างเฉยๆ / ยังไม่ค่อยตรง 💭",
                                    "data": "action=feedback_rate&stars=2",
                                    "displayText": "ให้คะแนนความแม่นยำ: 2 ดาว ⭐⭐"
                                }
                            },
                            {
                                "type": "button",
                                "style": "secondary",
                                "color": "#2e1065",
                                "height": "sm",
                                "action": {
                                    "type": "postback",
                                    "label": "⭐ ไม่ค่อยตรงเท่าไหร่ 🌧️",
                                    "data": "action=feedback_rate&stars=1",
                                    "displayText": "ให้คะแนนความแม่นยำ: 1 ดาว ⭐"
                                }
                            }
                        ]
                    },
                    {"type": "text", "text": "💡 หลังกดดาว คุณสามารถพิมพ์ข้อความคอมเมนต์ส่งเข้ามาในแชตนี้ได้ทันที หรือแตะปุ่มด้านล่างเพื่อเขียนบนเว็บครับ", "size": "xxs", "color": "#94a3b8", "wrap": True, "margin": "md"}
                ]
            },
            "footer": {
                "type": "box",
                "layout": "vertical",
                "backgroundColor": "#0d0620",
                "paddingAll": "14px",
                "paddingTop": "0px",
                "contents": [
                    {
                        "type": "button",
                        "style": "primary",
                        "color": "#7c3aed",
                        "height": "sm",
                        "action": {
                            "type": "uri",
                            "label": "📝 เปิดแบบประเมินละเอียดบนเว็บ",
                            "uri": f"{web_url}#feedback"
                        }
                    }
                ]
            }
        },
        "quickReply": {
            "items": [
                {"type": "action", "action": {"type": "postback", "label": "⭐⭐⭐⭐⭐ 5 ดาว", "data": "action=feedback_rate&stars=5", "displayText": "ให้คะแนน 5 ดาว ⭐⭐⭐⭐⭐"}},
                {"type": "action", "action": {"type": "postback", "label": "⭐⭐⭐⭐ 4 ดาว", "data": "action=feedback_rate&stars=4", "displayText": "ให้คะแนน 4 ดาว ⭐⭐⭐⭐"}},
                {"type": "action", "action": {"type": "postback", "label": "⭐⭐⭐ 3 ดาว", "data": "action=feedback_rate&stars=3", "displayText": "ให้คะแนน 3 ดาว ⭐⭐⭐"}},
                {"type": "action", "action": {"type": "message", "label": "🌟 สรุปดวงวันนี้", "text": "สรุปดวงวันนี้"}},
                {"type": "action", "action": {"type": "uri", "label": "📝 เขียนบนเว็บ", "uri": f"{web_url}#feedback"}}
            ]
        }
    }

def build_donation_flex(
    account_name: str = "นาย เสฏฐพงศ์ เลิศสกุลบรรลือ",
    bank_info: str = "พร้อมเพย์ (PromptPay) • ttb touch",
    qr_url: str = "https://plb-horoscope.vercel.app/qr_donate.jpg",
    account_en: str = "MR SETHAPONG LERTSAKULBUNLUE"
) -> dict:
    """Build a cute Canva-pastel donation / support flex card with PromptPay QR."""
    return {
        "type": "flex",
        "altText": f"☕ ร่วมสนับสนุนแม่หมอ PLB ({account_name})",
        "contents": {
            "type": "bubble",
            "size": "mega",
            "header": {
                "type": "box",
                "layout": "vertical",
                "backgroundColor": "#FDF2F8",
                "paddingAll": "18px",
                "contents": [
                    {"type": "text", "text": "☕ ร่วมสนับสนุนแม่หมอ PLB 💖", "weight": "bold", "color": "#BE185D", "size": "md"},
                    {"type": "text", "text": "สมทบทุนค่าน้ำชา กาแฟ & ค่าเซิร์ฟเวอร์ดูดวงฟรี ✨", "color": "#6B5B7B", "size": "xs", "margin": "xs", "wrap": True}
                ]
            },
            "body": {
                "type": "box",
                "layout": "vertical",
                "backgroundColor": "#FFFFFF",
                "paddingAll": "16px",
                "spacing": "md",
                "contents": [
                    {"type": "text", "text": "ขอบพระคุณทุกท่านจากใจจริงครับ 🙏✨", "weight": "bold", "size": "sm", "color": "#3D2C4E"},
                    {"type": "text", "text": "เงินสนับสนุนของคุณช่วยเป็นค่าน้ำชา กาแฟ และค่าเซิร์ฟเวอร์พัฒนาระบบดูดวงฟรีให้ทุกคนใช้งานได้อย่างต่อเนื่องครับ 🧸", "size": "xs", "color": "#5B4E6D", "wrap": True},
                    {
                        "type": "box",
                        "layout": "vertical",
                        "backgroundColor": "#FFFBF7",
                        "borderColor": "#FBCFE8",
                        "borderWidth": "1.5px",
                        "cornerRadius": "16px",
                        "paddingAll": "14px",
                        "contents": [
                            {"type": "text", "text": "💳 บัญชีพร้อมเพย์ (PromptPay):", "size": "xs", "weight": "bold", "color": "#BE185D"},
                            {"type": "text", "text": account_name, "size": "md", "weight": "bold", "color": "#3D2C4E", "margin": "xs"},
                            {"type": "text", "text": account_en, "size": "xxs", "color": "#7E6F91", "margin": "xs"},
                            {"type": "text", "text": f"🏦 {bank_info}", "size": "xs", "color": "#0369A1", "weight": "bold", "margin": "xs"},
                            {"type": "separator", "margin": "sm", "color": "#FCE7F3"},
                            {"type": "text", "text": "💡 แตะที่รูปภาพ QR Code ด้านบน เพื่อเปิดเต็มจอ บันทึกภาพลงมือถือ หรือสแกนผ่านแอปธนาคารได้ทันทีครับ", "size": "xxs", "color": "#5B4E6D", "wrap": True, "margin": "sm"}
                        ]
                    }
                ]
            },
            "footer": {
                "type": "box",
                "layout": "vertical",
                "backgroundColor": "#FFFBF7",
                "paddingAll": "14px",
                "spacing": "sm",
                "contents": [
                    {
                        "type": "button",
                        "style": "primary",
                        "color": "#EC4899",
                        "height": "sm",
                        "action": {
                            "type": "uri",
                            "label": "🔍 เปิดรูป QR Code เต็มจอ",
                            "uri": qr_url
                        }
                    },
                    {
                        "type": "box",
                        "layout": "horizontal",
                        "spacing": "sm",
                        "contents": [
                            {
                                "type": "button",
                                "style": "secondary",
                                "color": "#FFF4D9",
                                "height": "sm",
                                "action": {
                                    "type": "postback",
                                    "label": "🌟 ดูดวงรายวัน",
                                    "data": "action=daily_summary",
                                    "displayText": "สรุปดวงประจำวัน"
                                },
                                "flex": 1
                            },
                            {
                                "type": "button",
                                "style": "secondary",
                                "color": "#E2F9EF",
                                "height": "sm",
                                "action": {
                                    "type": "message",
                                    "label": "🎰 ขอเลขเด็ด",
                                    "text": "ขอเลขเด็ด"
                                },
                                "flex": 1
                            }
                        ]
                    }
                ]
            }
        },
        "quickReply": get_category_quick_reply()
    }

def get_category_quick_reply() -> dict:
    """Return Quick Reply items with the Top 3 most popular features always first."""
    return {
        "items": [
            {
                "type": "action",
                "action": {
                    "type": "message",
                    "label": "🌟 ดูดวงรายวัน",
                    "text": "สรุปดวงประจำวัน"
                }
            },
            {
                "type": "action",
                "action": {
                    "type": "message",
                    "label": "👕 สีเสื้อมงคล",
                    "text": "สีเสื้อมงคล"
                }
            },
            {
                "type": "action",
                "action": {
                    "type": "message",
                    "label": "🎰 ขอเลขเด็ด",
                    "text": "ขอเลขเด็ด"
                }
            },
            {
                "type": "action",
                "action": {
                    "type": "message",
                    "label": "🔮 หมวดอื่น ๆ",
                    "text": "เลือกหมวดอยากจะดูหมวดไหน"
                }
            },
            {
                "type": "action",
                "action": {
                    "type": "message",
                    "label": "☕ สนับสนุนแม่หมอ",
                    "text": "สนับสนุนแม่หมอ"
                }
            },
            {
                "type": "action",
                "action": {
                    "type": "message",
                    "label": "📍 เปลี่ยนที่จร",
                    "text": "เปลี่ยนสถานที่จร"
                }
            }
        ]
    }

def build_share_flex(web_url: str = "https://plb-horoscope.vercel.app") -> dict:
    """Build an upgraded multi-channel share invitation card for LINE OA."""
    web_url = web_url or "https://plb-horoscope.vercel.app"
    return {
        "type": "flex",
        "altText": "ชวนเพื่อนมาดูดวงกับน้องหมีแม่หมอพยากรณ์ 🐻‍❄️✨",
        "contents": {
            "type": "bubble",
            "size": "mega",
            "hero": {
                "type": "image",
                "url": f"{web_url}/bear_share_3d.jpg",
                "size": "full",
                "aspectRatio": "20:13",
                "aspectMode": "cover"
            },
            "header": {
                "type": "box",
                "layout": "vertical",
                "backgroundColor": "#0b0f19",
                "paddingAll": "16px",
                "contents": [
                    {"type": "text", "text": "🐻‍❄️ น้องหมีชวนเพื่อนมู • ส่งต่อความเฮง ✨", "weight": "bold", "color": "#fbbf24", "size": "md"},
                    {"type": "text", "text": "แชร์ความแม่นยำให้เพื่อน ๆ เช็กดวง & รับพลังบวกฟรี!", "color": "#94a3b8", "size": "xxs"}
                ]
            },
            "body": {
                "type": "box",
                "layout": "vertical",
                "backgroundColor": "#0f172a",
                "paddingAll": "16px",
                "contents": [
                    {"type": "text", "text": "ส่งต่อความเฮงให้เพื่อนของคุณ 💖", "weight": "bold", "size": "sm", "color": "#f8fafc"},
                    {"type": "text", "text": "ชวนเพื่อนมารู้จักลัคนาราศีที่แท้จริง ตรวจเช็กสีเสื้อมงคล และเสี่ยงเซียมซีฟรีตลอด 24 ชั่วโมงครับ 🔮", "size": "xs", "color": "#cbd5e1", "wrap": True, "margin": "xs"},
                    {
                        "type": "box",
                        "layout": "vertical",
                        "margin": "md",
                        "backgroundColor": "#1e293b",
                        "cornerRadius": "12px",
                        "paddingAll": "12px",
                        "contents": [
                            {"type": "text", "text": "📲 LINE ID สำหรับเพิ่มเพื่อน:", "size": "xs", "color": "#38bdf8", "weight": "bold"},
                            {"type": "text", "text": "@374xcoto", "size": "lg", "weight": "bold", "color": "#fbbf24", "margin": "xs"},
                            {"type": "text", "text": "หรือแชร์ลิงก์: https://line.me/R/ti/p/@374xcoto", "size": "xxs", "color": "#94a3b8", "margin": "xs"}
                        ]
                    }
                ]
            },
            "footer": {
                "type": "box",
                "layout": "vertical",
                "backgroundColor": "#0b0f19",
                "paddingAll": "12px",
                "spacing": "sm",
                "contents": [
                    {
                        "type": "button",
                        "style": "primary",
                        "color": "#059669",
                        "action": {
                            "type": "uri",
                            "label": "📤 แตะเพื่อแชร์ให้เพื่อนใน LINE",
                            "uri": "https://line.me/R/nv/recommendOA/@374xcoto"
                        }
                    },
                    {
                        "type": "button",
                        "style": "secondary",
                        "color": "#1e293b",
                        "action": {
                            "type": "message",
                            "label": "🖼️ รับรูปโปสเตอร์ & QR Code",
                            "text": "โปสเตอร์"
                        }
                    },
                    {
                        "type": "button",
                        "style": "secondary",
                        "color": "#1e293b",
                        "action": {
                            "type": "uri",
                            "label": "🌐 Social Share Hub (FB / X / IG)",
                            "uri": f"{web_url}#share"
                        }
                    }
                ]
            }
        }
    }

def build_poster_preview_flex(web_url: str = "https://plb-horoscope.vercel.app") -> dict:
    """Build a poster preview Flex card with download and share links."""
    web_url = web_url or "https://plb-horoscope.vercel.app"
    return {
        "type": "flex",
        "altText": "🖼️ โปสเตอร์ชวนเพื่อนมู & QR Code น้องหมีแม่หมอ 🐻‍❄️✨",
        "contents": {
            "type": "bubble",
            "size": "mega",
            "hero": {
                "type": "image",
                "url": f"{web_url}/share_poster.jpg",
                "size": "full",
                "aspectRatio": "9:16",
                "aspectMode": "cover",
                "action": {
                    "type": "uri",
                    "uri": f"{web_url}/share_poster.jpg"
                }
            },
            "header": {
                "type": "box",
                "layout": "vertical",
                "backgroundColor": "#0b0f19",
                "paddingAll": "14px",
                "contents": [
                    {"type": "text", "text": "🖼️ โปสเตอร์ชวนเพื่อนมู & QR Code ✨", "weight": "bold", "color": "#fbbf24", "size": "md"},
                    {"type": "text", "text": "Thai Daily Horoscope • LINE OA: @374xcoto", "color": "#94a3b8", "size": "xxs"}
                ]
            },
            "body": {
                "type": "box",
                "layout": "vertical",
                "backgroundColor": "#0f172a",
                "paddingAll": "16px",
                "contents": [
                    {"type": "text", "text": "เซฟรูปโปสเตอร์นี้ไปแชร์ได้ทันที 🐻‍❄️💖", "weight": "bold", "size": "sm", "color": "#f8fafc"},
                    {"type": "text", "text": "โพสต์ลง IG Story, Facebook, Twitter, Threads หรือแชร์เข้ากลุ่ม LINE ให้เพื่อน ๆ สแกนเพิ่มเพื่อนได้ง่าย ๆ เลยครับ!", "size": "xs", "color": "#cbd5e1", "wrap": True, "margin": "xs"}
                ]
            },
            "footer": {
                "type": "box",
                "layout": "vertical",
                "backgroundColor": "#0b0f19",
                "paddingAll": "12px",
                "spacing": "sm",
                "contents": [
                    {
                        "type": "button",
                        "style": "primary",
                        "color": "#f59e0b",
                        "action": {
                            "type": "uri",
                            "label": "📥 แตะเพื่อเปิด/บันทึกรูปโปสเตอร์ HD",
                            "uri": f"{web_url}/share_poster.jpg"
                        }
                    },
                    {
                        "type": "button",
                        "style": "secondary",
                        "color": "#059669",
                        "action": {
                            "type": "uri",
                            "label": "📤 แนะนำเพื่อนผ่าน LINE OA",
                            "uri": "https://line.me/R/nv/recommendOA/@374xcoto"
                        }
                    }
                ]
            }
        }
    }



def build_lucky_numbers_flex(user: dict, horoscope: dict, web_url: str = "https://plb-horoscope.vercel.app") -> dict:
    """Build a cute Canva-pastel 3-Digit Precision Lottery Flex card (งวด 1 & 16)."""
    web_url = web_url or "https://plb-horoscope.vercel.app"
    pb_meta = get_postback_meta(user) if user else ""
    lucky_info = horoscope.get("luckyInfo", {})
    nums = (lucky_info.get("luckyNumbers") or [9, 5, 8])[:3]
    while len(nums) < 3:
        nums.append((nums[-1] + 2) % 10 if nums else 9)

    user_name = user.get("name", "ผู้ใช้") if user else "ผู้ใช้"
    asc_name = horoscope.get("natalChart", {}).get("ascendant", {}).get("signName", "เมษ")

    run_main = lucky_info.get("runningNumber", nums[0])
    run_bak = lucky_info.get("runningBackup", nums[1])
    two_digits = lucky_info.get("twoDigits") or [f"{nums[0]}{nums[1]}", f"{nums[0]}{nums[2]}", f"{nums[1]}{nums[2]}"]
    two_digits_rev = lucky_info.get("twoDigitsReversed") or [f"{nums[1]}{nums[0]}", f"{nums[2]}{nums[0]}", f"{nums[2]}{nums[1]}"]
    three_digits = lucky_info.get("threeDigits") or [f"{nums[0]}{nums[1]}{nums[2]}", f"{nums[1]}{nums[0]}{nums[2]}"]
    draw_chart_summary = lucky_info.get("drawChartSummary", "")

    fortune_score = lucky_info.get("fortuneScore", 78)
    fortune_tier = lucky_info.get("fortuneTier", "✨ โชคลาภโดดเด่นมีลุ้น")
    fortune_advice = lucky_info.get("fortuneAdvice", "เสี่ยงโชคตามกำลังทรัพย์ ไม่โลภเกินตัว")
    astro_roots = lucky_info.get("personalAstroRoots", [])

    period_title = lucky_info.get("lotteryPeriodTitle", "")
    period_short = lucky_info.get("lotteryPeriodShort", "")
    is_draw_day = lucky_info.get("isLotteryDay", False)

    ausp_time = lucky_info.get("auspiciousTime", "ช่วงเช้า 09:00 - 11:00 น.")
    time_display = ausp_time.split("(")[0].strip() + " น." if "(" in ausp_time else ausp_time
    direction = lucky_info.get("luckyDirection", "ทิศใต้")

    meter_color = "#10B981" if fortune_score >= 80 else ("#F59E0B" if fortune_score >= 65 else "#8B5CF6")

    astro_roots_contents = [
        {"type": "text", "text": "🔮 วิเคราะห์โหราศาสตร์ทั้ง 3 หลัก", "size": "xs", "color": "#6D28D9", "weight": "bold"}
    ]
    if draw_chart_summary:
        astro_roots_contents.append({
            "type": "text",
            "text": f"🪐 {draw_chart_summary}",
            "size": "xxs",
            "color": "#7C6F8C",
            "wrap": True
        })
    for r in astro_roots[:3]:
        astro_roots_contents.append({
            "type": "text",
            "text": f"• เลข {r.get('num')}: {r.get('desc')}",
            "size": "xxs",
            "color": "#4A3B5C",
            "wrap": True
        })

    status_label = "🎯 วันหวยออกวันนี้!" if is_draw_day else (period_short or "ประจำงวด")
    status_color = "#E11D48" if is_draw_day else "#047857"
    sub_title_text = f"คุณ {user_name} • ลัคนาราศี{asc_name}"
    if period_title:
        sub_title_text += f"\n{period_title}"

    # 3 Big Cute Canva Pastel Number Stickers!
    token_styles = [
        ("#FFF4D9", "#F59E0B", "#B45309", "🔥 วิ่งเด่น"),
        ("#F3ECFF", "#A78BFA", "#6D28D9", "💰 คู่ลาภะ"),
        ("#E0F2FE", "#38BDF8", "#0369A1", "✨ เสริมดวง")
    ]
    token_boxes = []
    for idx in range(3):
        bg, bd, fg, lbl = token_styles[idx]
        token_boxes.append({
            "type": "box",
            "layout": "vertical",
            "backgroundColor": bg,
            "cornerRadius": "16px",
            "paddingAll": "10px",
            "flex": 1,
            "alignItems": "center",
            "justifyContent": "center",
            "borderColor": bd,
            "borderWidth": "2px" if idx == 0 else "1.5px",
            "contents": [
                {"type": "text", "text": str(nums[idx]), "size": "3xl", "color": fg, "weight": "bold"},
                {"type": "text", "text": lbl, "size": "xxs", "color": "#5B4E6D", "weight": "bold", "margin": "xs"}
            ]
        })

    bubble = {
        "type": "bubble",
        "size": "mega",
        "header": {
            "type": "box",
            "layout": "vertical",
            "backgroundColor": "#E2F9EF",
            "paddingAll": "18px",
            "contents": [
                {
                    "type": "box",
                    "layout": "horizontal",
                    "alignItems": "center",
                    "contents": [
                        {"type": "text", "text": "🎰 เลขเด็ด 3 หลักเน้น ๆ", "weight": "bold", "color": "#047857", "size": "md", "flex": 1},
                        {"type": "text", "text": status_label, "size": "xs", "color": status_color, "weight": "bold", "align": "end", "flex": 0}
                    ]
                },
                {
                    "type": "text",
                    "text": sub_title_text,
                    "color": "#4A3B5C",
                    "size": "xs",
                    "margin": "xs",
                    "wrap": True
                }
            ]
        },
        "body": {
            "type": "box",
            "layout": "vertical",
            "backgroundColor": "#FFFFFF",
            "paddingAll": "16px",
            "spacing": "md",
            "contents": [
                # 1. 3 Core Precision Digits (Canva Pastel Stickers)
                {
                    "type": "box",
                    "layout": "vertical",
                    "backgroundColor": "#FFFBF7",
                    "borderColor": "#E9D5FF",
                    "borderWidth": "1px",
                    "cornerRadius": "16px",
                    "paddingAll": "12px",
                    "spacing": "sm",
                    "contents": [
                        {"type": "text", "text": f"🍀 3 หลักคัดเน้นประจำ{period_short or 'งวดนี้'} (ลัคนา{asc_name})", "size": "xs", "color": "#3D2C4E", "weight": "bold", "align": "center"},
                        {
                            "type": "box",
                            "layout": "horizontal",
                            "spacing": "sm",
                            "contents": token_boxes
                        },
                        {
                            "type": "box",
                            "layout": "horizontal",
                            "backgroundColor": "#FFF4D9",
                            "cornerRadius": "99px",
                            "paddingStart": "12px",
                            "paddingEnd": "12px",
                            "paddingTop": "5px",
                            "paddingBottom": "5px",
                            "justifyContent": "center",
                            "contents": [
                                {"type": "text", "text": f"🔥 เลขวิ่ง / รูด (บน-ล่าง):  เด่น {run_main}   •   รอง {run_bak}", "size": "xs", "color": "#B45309", "weight": "bold", "align": "center"}
                            ]
                        }
                    ]
                },
                # 2. Actionable 2-Digit & 3-Digit Betting Cards
                {
                    "type": "box",
                    "layout": "horizontal",
                    "spacing": "sm",
                    "contents": [
                        {
                            "type": "box",
                            "layout": "vertical",
                            "backgroundColor": "#EFF6FF",
                            "borderColor": "#BFDBFE",
                            "borderWidth": "1px",
                            "cornerRadius": "14px",
                            "paddingAll": "12px",
                            "flex": 1,
                            "contents": [
                                {"type": "text", "text": "🎯 2 ตัวเน้น (3 คู่)", "size": "xs", "color": "#0369A1", "weight": "bold"},
                                {"type": "text", "text": " • ".join(two_digits), "size": "md", "color": "#1E293B", "weight": "bold", "margin": "xs", "wrap": True},
                                {"type": "text", "text": f"กันกลับ: {' • '.join(two_digits_rev)}", "size": "xxs", "color": "#64748B", "margin": "xs", "wrap": True}
                            ]
                        },
                        {
                            "type": "box",
                            "layout": "vertical",
                            "backgroundColor": "#FDF2F8",
                            "borderColor": "#FBCFE8",
                            "borderWidth": "1px",
                            "cornerRadius": "14px",
                            "paddingAll": "12px",
                            "flex": 1,
                            "contents": [
                                {"type": "text", "text": "💎 3 ตัวตรง-โต๊ด", "size": "xs", "color": "#BE185D", "weight": "bold"},
                                {"type": "text", "text": three_digits[0], "size": "xl", "color": "#9D174D", "weight": "bold", "margin": "xs"},
                                {"type": "text", "text": f"ตัวกัน: {three_digits[1]}" if len(three_digits) > 1 else "ตรง-โต๊ดเน้นชุดเดียว", "size": "xxs", "color": "#64748B", "margin": "xs"}
                            ]
                        }
                    ]
                },
                # 3. Draw Fortune Meter
                {
                    "type": "box",
                    "layout": "vertical",
                    "backgroundColor": "#ECFDF5",
                    "borderColor": "#A7F3D0",
                    "borderWidth": "1px",
                    "cornerRadius": "14px",
                    "paddingAll": "12px",
                    "contents": [
                        {
                            "type": "box",
                            "layout": "horizontal",
                            "alignItems": "center",
                            "contents": [
                                {"type": "text", "text": f"✨ เกณฑ์ถูกรางวัล ({period_short or 'งวดนี้'})", "size": "xs", "color": "#065F46", "weight": "bold", "flex": 1},
                                {"type": "text", "text": f"{fortune_score}%", "size": "lg", "color": meter_color, "weight": "bold"}
                            ]
                        },
                        {
                            "type": "box",
                            "layout": "vertical",
                            "margin": "xs",
                            "contents": [
                                make_progress_bar(fortune_score, fill_color=meter_color, bg_color="#D1FAE5", height="6px")
                            ]
                        },
                        {"type": "text", "text": fortune_tier, "size": "xxs", "color": "#047857", "margin": "xs", "wrap": True}
                    ]
                },
                # 4. Astrological Proof + Time & Direction
                {
                    "type": "box",
                    "layout": "vertical",
                    "backgroundColor": "#FAF7FF",
                    "borderColor": "#EDE9FE",
                    "borderWidth": "1px",
                    "cornerRadius": "14px",
                    "paddingAll": "12px",
                    "spacing": "xs",
                    "contents": [
                        *astro_roots_contents,
                        {"type": "separator", "color": "#EDE9FE", "margin": "xs"},
                        {"type": "text", "text": f"⏰ ฤกษ์ซื้อสลาก: {time_display}", "size": "xxs", "color": "#3D2C4E", "wrap": True},
                        {"type": "text", "text": f"🧭 ทิศนำโชค: {direction}", "size": "xxs", "color": "#4A3B5C", "wrap": True},
                        {"type": "text", "text": f"💡 {fortune_advice}", "size": "xxs", "color": "#B45309", "wrap": True, "margin": "xs"}
                    ]
                }
            ]
        },
        "footer": {
            "type": "box",
            "layout": "vertical",
            "backgroundColor": "#FFFBF7",
            "paddingAll": "14px",
            "spacing": "sm",
            "contents": [
                {
                    "type": "box",
                    "layout": "horizontal",
                    "spacing": "sm",
                    "contents": [
                        {
                            "type": "button",
                            "style": "primary",
                            "color": "#F59E0B",
                            "height": "sm",
                            "action": {
                                "type": "postback" if pb_meta else "message",
                                "label": "🌟 ดูดวงรายวัน",
                                "data": f"action=daily_summary{pb_meta}" if pb_meta else "สรุปดวงประจำวัน",
                                "displayText": "ดูดวงรายวัน"
                            },
                            "flex": 1
                        },
                        {
                            "type": "button",
                            "style": "primary",
                            "color": "#8B5CF6",
                            "height": "sm",
                            "action": {
                                "type": "postback" if pb_meta else "message",
                                "label": "👕 สีเสื้อมงคล",
                                "data": f"action=lucky_colors{pb_meta}" if pb_meta else "สีเสื้อมงคล",
                                "displayText": "สีเสื้อมงคล"
                            },
                            "flex": 1
                        }
                    ]
                },
                {
                    "type": "button",
                    "style": "secondary",
                    "color": "#D1FAE5",
                    "height": "sm",
                    "action": {
                        "type": "uri",
                        "label": "🌐 ดูแบบเต็มบนเว็บ",
                        "uri": make_liff_url(f"{web_url}/", user, "tab=lottery") if user else f"{web_url}/?tab=lottery"
                    }
                }
            ]
        }
    }

    alt_text_str = f"🎰 เลขเด็ด 3 หลัก {period_short}: วิ่ง {run_main} • {nums[0]} - {nums[1]} - {nums[2]} (3 ตัว {three_digits[0]}) ✨" if period_short else f"🎰 เลขเด็ด 3 หลักเฉพาะดวงคุณ: {nums[0]} - {nums[1]} - {nums[2]} ✨"

    return {
        "type": "flex",
        "altText": alt_text_str,
        "contents": bubble,
        "quickReply": get_category_quick_reply()
    }

def get_color_style(raw_name: str, is_avoid: bool = False) -> dict:
    """Map Thai color name to rich color scheme and matching shirt icon key."""
    name = raw_name.lower().strip()
    if is_avoid:
        if any(k in name for k in ["ดำ", "เทา"]):
            return {"name": raw_name.strip(), "bg": "#18181b", "border": "#ef4444", "text": "#fca5a5", "key": "black"}
        if any(k in name for k in ["ม่วง"]):
            return {"name": raw_name.strip(), "bg": "#3b0764", "border": "#ef4444", "text": "#fca5a5", "key": "purple"}
        if any(k in name for k in ["แดง"]):
            return {"name": raw_name.strip(), "bg": "#450a0a", "border": "#ef4444", "text": "#fca5a5", "key": "red"}
        if any(k in name for k in ["เขียว"]):
            return {"name": raw_name.strip(), "bg": "#064e3b", "border": "#ef4444", "text": "#fca5a5", "key": "green"}
        if any(k in name for k in ["ขาว"]):
            return {"name": raw_name.strip(), "bg": "#1e293b", "border": "#ef4444", "text": "#fca5a5", "key": "white"}
        return {"name": raw_name.strip(), "bg": "#450a0a", "border": "#ef4444", "text": "#fca5a5", "key": "avoid"}

    if any(k in name for k in ["เขียว", "ตอง", "มรกต"]):
        return {"name": raw_name.strip(), "bg": "#064e3b", "border": "#10b981", "text": "#6ee7b7", "key": "green"}
    if any(k in name for k in ["ส้ม", "อิฐ"]):
        return {"name": raw_name.strip(), "bg": "#7c2d12", "border": "#f97316", "text": "#fdba74", "key": "orange"}
    if any(k in name for k in ["ทอง", "อำพัน"]):
        return {"name": raw_name.strip(), "bg": "#713f12", "border": "#eab308", "text": "#fef08a", "key": "gold"}
    if any(k in name for k in ["เหลือง", "ครีม"]):
        return {"name": raw_name.strip(), "bg": "#713f12", "border": "#facc15", "text": "#fef9c3", "key": "yellow"}
    if any(k in name for k in ["ฟ้า", "คราม"]):
        return {"name": raw_name.strip(), "bg": "#0c4a6e", "border": "#38bdf8", "text": "#bae6fd", "key": "blue"}
    if any(k in name for k in ["น้ำเงิน"]):
        return {"name": raw_name.strip(), "bg": "#1e3a8a", "border": "#3b82f6", "text": "#bfdbfe", "key": "navy"}
    if any(k in name for k in ["ชมพู", "บานเย็น", "โรสโกลด์"]):
        return {"name": raw_name.strip(), "bg": "#701a75", "border": "#ec4899", "text": "#fbcfe8", "key": "pink"}
    if any(k in name for k in ["ม่วง", "มะปราง"]):
        return {"name": raw_name.strip(), "bg": "#4c1d95", "border": "#a855f7", "text": "#e9d5ff", "key": "purple"}
    if any(k in name for k in ["แดง", "ทับทิม", "เพลิง"]):
        return {"name": raw_name.strip(), "bg": "#7f1d1d", "border": "#ef4444", "text": "#fecaca", "key": "red"}
    if any(k in name for k in ["ขาว", "เงิน", "บรอนซ์", "นวล"]):
        return {"name": raw_name.strip(), "bg": "#334155", "border": "#e2e8f0", "text": "#ffffff", "key": "white"}
    if any(k in name for k in ["ดำ", "เทา", "ควัน"]):
        return {"name": raw_name.strip(), "bg": "#18181b", "border": "#71717a", "text": "#e4e4e7", "key": "black"}
    return {"name": raw_name.strip(), "bg": "#1e293b", "border": "#64748b", "text": "#f8fafc", "key": "gold"}

def parse_color_chips(color_inputs, is_avoid: bool = False):
    """Split color strings by delimiters and convert into styled chip dictionaries."""
    raw_list = []
    if isinstance(color_inputs, str):
        raw_list = [color_inputs]
    elif isinstance(color_inputs, (list, tuple)):
        raw_list = list(color_inputs)
        
    extracted_names = []
    for item in raw_list:
        if not item:
            continue
        parts = re.split(r'[/,]|หรือ', str(item))
        for p in parts:
            cleaned = p.strip()
            if cleaned:
                extracted_names.append(cleaned)
                
    chips = []
    for name in extracted_names:
        chips.append(get_color_style(name, is_avoid=is_avoid))
    return chips

def make_color_swatches_box(color_inputs, is_avoid: bool = False, web_url: str = "https://plb-horoscope.vercel.app") -> dict:
    """Generate visual shirt chips/swatches with dynamic matching color shirt icons."""
    web_url = web_url or "https://plb-horoscope.vercel.app"
    chips = parse_color_chips(color_inputs, is_avoid=is_avoid)
    if not chips:
        chips = [{"name": "ตามสะดวก", "bg": "#1e293b", "border": "#64748b", "text": "#f8fafc", "key": "gold"}]
        
    rows = []
    row = []
    for c in chips:
        shirt_icon_url = f"{web_url}/shirts/shirt_{c.get('key', 'gold')}.png"
        chip_box = {
            "type": "box",
            "layout": "horizontal",
            "backgroundColor": c["bg"],
            "cornerRadius": "14px",
            "paddingStart": "8px",
            "paddingEnd": "12px",
            "paddingTop": "6px",
            "paddingBottom": "6px",
            "borderWidth": "1.5px",
            "borderColor": c["border"],
            "alignItems": "center",
            "spacing": "xs",
            "contents": [
                {
                    "type": "image",
                    "url": shirt_icon_url,
                    "size": "xxs",
                    "aspectRatio": "1:1",
                    "aspectMode": "fit",
                    "flex": 0
                },
                {
                    "type": "text",
                    "text": c["name"],
                    "color": c["text"],
                    "weight": "bold",
                    "size": "xs",
                    "flex": 0
                }
            ]
        }
        row.append(chip_box)
        if len(row) == 2:
            rows.append({
                "type": "box",
                "layout": "horizontal",
                "spacing": "sm",
                "contents": row
            })
            row = []
    if row:
        rows.append({
            "type": "box",
            "layout": "horizontal",
            "spacing": "sm",
            "contents": row
        })
        
    if len(rows) == 1:
        rows[0]["margin"] = "sm"
        return rows[0]
    else:
        return {
            "type": "box",
            "layout": "vertical",
            "spacing": "xs",
            "margin": "sm",
            "contents": rows
        }

def build_lucky_colors_flex(user: dict, horoscope: dict, web_url: str = "https://plb-horoscope.vercel.app") -> dict:
    """Build a cute Canva-pastel Flex card for daily lucky shirt colors."""
    web_url = web_url or "https://plb-horoscope.vercel.app"
    pb_meta = get_postback_meta(user) if user else ""
    lucky_info = horoscope.get("luckyInfo", {})
    user_name = user.get("name", "ผู้ใช้") if user else "ผู้ใช้"
    asc_name = horoscope.get("natalChart", {}).get("ascendant", {}).get("signName", "เมษ")

    ausp_colors = lucky_info.get("auspiciousColors", {})
    work_colors = ausp_colors.get("work", ["สีฟ้าสว่าง"])
    wealth_colors = ausp_colors.get("wealth", ["สีแดงทับทิม"])
    love_colors = ausp_colors.get("love", ["สีส้มประกายทอง"])
    avoid_colors = lucky_info.get("inauspiciousColors", ["สีม่วง / ดำ"])

    amulet = lucky_info.get("auspiciousAmulet", "หินไหมทอง, อัญมณีประจำวัน")
    good_deed = lucky_info.get("goodDeedAdvice", "ทำบุญค่าน้ำค่าไฟ เติมน้ำมันตะเกียง")

    bubble = {
        "type": "bubble",
        "size": "mega",
        "header": {
            "type": "box",
            "layout": "vertical",
            "backgroundColor": "#F3ECFF",
            "paddingAll": "18px",
            "contents": [
                {
                    "type": "box",
                    "layout": "horizontal",
                    "alignItems": "center",
                    "contents": [
                        {"type": "text", "text": "👕 สีเสื้อมงคลวันนี้ ✨", "weight": "bold", "color": "#6D28D9", "size": "md", "flex": 1},
                        {"type": "text", "text": "มหาทักษา", "color": "#7C3AED", "size": "xs", "align": "end", "flex": 0}
                    ]
                },
                {
                    "type": "text",
                    "text": f"คุณ {user_name} • ลัคนาราศี{asc_name}",
                    "color": "#6B5B7B",
                    "size": "xs",
                    "margin": "xs",
                    "wrap": True
                }
            ]
        },
        "body": {
            "type": "box",
            "layout": "vertical",
            "backgroundColor": "#FFFFFF",
            "paddingAll": "16px",
            "spacing": "sm",
            "contents": [
                {
                    "type": "box",
                    "layout": "vertical",
                    "backgroundColor": "#EFF6FF",
                    "borderColor": "#BFDBFE",
                    "borderWidth": "1px",
                    "cornerRadius": "14px",
                    "paddingAll": "12px",
                    "contents": [
                        {"type": "text", "text": "💼 การงาน & บารมี (เดช)", "size": "xs", "color": "#0369A1", "weight": "bold"},
                        make_color_swatches_box(work_colors, is_avoid=False, web_url=web_url)
                    ]
                },
                {
                    "type": "box",
                    "layout": "vertical",
                    "backgroundColor": "#ECFDF5",
                    "borderColor": "#A7F3D0",
                    "borderWidth": "1px",
                    "cornerRadius": "14px",
                    "paddingAll": "12px",
                    "contents": [
                        {"type": "text", "text": "💰 การเงิน & โชคลาภ (ศรี)", "size": "xs", "color": "#047857", "weight": "bold"},
                        make_color_swatches_box(wealth_colors, is_avoid=False, web_url=web_url)
                    ]
                },
                {
                    "type": "box",
                    "layout": "vertical",
                    "backgroundColor": "#FDF2F8",
                    "borderColor": "#FBCFE8",
                    "borderWidth": "1px",
                    "cornerRadius": "14px",
                    "paddingAll": "12px",
                    "contents": [
                        {"type": "text", "text": "💖 เสน่ห์ & เมตตา (มนตรี)", "size": "xs", "color": "#BE185D", "weight": "bold"},
                        make_color_swatches_box(love_colors, is_avoid=False, web_url=web_url)
                    ]
                },
                {
                    "type": "box",
                    "layout": "vertical",
                    "backgroundColor": "#FFF1F2",
                    "borderColor": "#FECDD3",
                    "borderWidth": "1px",
                    "cornerRadius": "14px",
                    "paddingAll": "12px",
                    "contents": [
                        {"type": "text", "text": "⛔ สีกาลกิณี (ควรหลีกเลี่ยง)", "size": "xs", "color": "#BE123C", "weight": "bold"},
                        make_color_swatches_box(avoid_colors, is_avoid=True, web_url=web_url)
                    ]
                },
                {
                    "type": "box",
                    "layout": "vertical",
                    "backgroundColor": "#FFFBF5",
                    "borderColor": "#FDE68A",
                    "borderWidth": "1px",
                    "cornerRadius": "14px",
                    "paddingAll": "12px",
                    "spacing": "xs",
                    "contents": [
                        {"type": "text", "text": f"💎 ของมงคล: {amulet}", "size": "xxs", "color": "#4A3B5C", "wrap": True},
                        {"type": "text", "text": f"🕊️ เสริมดวง: {good_deed}", "size": "xxs", "color": "#6B5B7B", "wrap": True}
                    ]
                }
            ]
        },
        "footer": {
            "type": "box",
            "layout": "vertical",
            "backgroundColor": "#FFFBF7",
            "paddingAll": "14px",
            "spacing": "sm",
            "contents": [
                {
                    "type": "box",
                    "layout": "horizontal",
                    "spacing": "sm",
                    "contents": [
                        {
                            "type": "button",
                            "style": "primary",
                            "color": "#F59E0B",
                            "height": "sm",
                            "action": {
                                "type": "postback" if pb_meta else "message",
                                "label": "🌟 ดูดวงรายวัน",
                                "data": f"action=daily_summary{pb_meta}" if pb_meta else "สรุปดวงประจำวัน",
                                "displayText": "ดูดวงรายวัน"
                            },
                            "flex": 1
                        },
                        {
                            "type": "button",
                            "style": "primary",
                            "color": "#10B981",
                            "height": "sm",
                            "action": {
                                "type": "postback" if pb_meta else "message",
                                "label": "🎰 ขอเลขเด็ด",
                                "data": f"action=lucky_numbers{pb_meta}" if pb_meta else "ขอเลขเด็ด",
                                "displayText": "ขอเลขเด็ด"
                            },
                            "flex": 1
                        }
                    ]
                },
                {
                    "type": "button",
                    "style": "secondary",
                    "color": "#EDE9FE",
                    "height": "sm",
                    "action": {
                        "type": "uri",
                        "label": "🌐 ดูแบบเต็มบนเว็บ",
                        "uri": make_liff_url(f"{web_url}/", user, "tab=shirt") if user else f"{web_url}/?tab=shirt"
                    }
                }
            ]
        }
    }

    return {
        "type": "flex",
        "altText": "👕 สีเสื้อมงคลวันนี้ เสริมงาน-การเงิน-เสน่ห์ ✨",
        "contents": bubble,
        "quickReply": get_category_quick_reply()
    }

def build_noon_reminder_flex(web_url: str = "https://plb-horoscope.vercel.app") -> dict:
    """Build cute polar bear midday noon reminder and invitation flex card."""
    web_url = web_url or "https://plb-horoscope.vercel.app"
    bubble = {
        "type": "bubble",
        "size": "mega",
        "hero": {
            "type": "image",
            "url": f"{web_url}/bear_fortune.jpg",
            "size": "full",
            "aspectRatio": "20:13",
            "aspectMode": "cover"
        },
        "header": {
            "type": "box",
            "layout": "vertical",
            "backgroundColor": "#030712",
            "paddingAll": "16px",
            "contents": [
                {
                    "type": "box",
                    "layout": "horizontal",
                    "contents": [
                        {"type": "text", "text": "🍱 พักเที่ยงเติมพลัง & เช็กดวงบ่ายนี้ ✨", "weight": "bold", "color": "#fbbf24", "size": "md", "flex": 1},
                        {"type": "text", "text": "PLB โหราศาสตร์", "color": "#94a3b8", "size": "xxs", "align": "end"}
                    ]
                },
                {
                    "type": "text",
                    "text": "เติมความสดใสยามบ่าย วาสนาเปิดรับทรัพย์ 🐻‍❄️💖",
                    "color": "#cbd5e1",
                    "size": "xs",
                    "margin": "xs"
                }
            ]
        },
        "body": {
            "type": "box",
            "layout": "vertical",
            "backgroundColor": "#070b19",
            "paddingAll": "16px",
            "spacing": "sm",
            "contents": [
                {
                    "type": "box",
                    "layout": "vertical",
                    "backgroundColor": "#1e1b4b",
                    "cornerRadius": "12px",
                    "paddingAll": "12px",
                    "borderColor": "#6366f1",
                    "borderWidth": "1px",
                    "contents": [
                        {
                            "type": "text",
                            "text": "พักสายตาสักนิด ทานข้าวเที่ยงให้อร่อยนะคร้าบ! 🍱\nบ่ายนี้ดาวศุภเคราะห์โคจรหนุนนำ แวะมาเช็กดวง เลขเด่น และสีเสื้อมงคลเสริมพลังใจกันน้า 🐻‍❄️✨",
                            "size": "xs",
                            "color": "#e0e7ff",
                            "wrap": True
                        }
                    ]
                },
                {
                    "type": "box",
                    "layout": "vertical",
                    "backgroundColor": "#0f172a",
                    "cornerRadius": "10px",
                    "paddingAll": "10px",
                    "borderColor": "#334155",
                    "borderWidth": "1px",
                    "spacing": "xs",
                    "contents": [
                        {
                            "type": "box",
                            "layout": "horizontal",
                            "contents": [
                                {"type": "text", "text": "🎰 เลขเด่นประจำวัน:", "size": "xxs", "color": "#fbbf24", "weight": "bold", "flex": 2},
                                {"type": "text", "text": "คำนวณตามมหาทักษาเปิดทรัพย์", "size": "xxs", "color": "#f8fafc", "flex": 3}
                            ]
                        },
                        {
                            "type": "box",
                            "layout": "horizontal",
                            "contents": [
                                {"type": "text", "text": "👕 สีเสื้อมงคล:", "size": "xxs", "color": "#818cf8", "weight": "bold", "flex": 2},
                                {"type": "text", "text": "เสริมเดช เสริมศรี เสริมมนตรีบ่ายนี้", "size": "xxs", "color": "#f8fafc", "flex": 3}
                            ]
                        },
                        {
                            "type": "box",
                            "layout": "horizontal",
                            "contents": [
                                {"type": "text", "text": "🌟 สรุปดวงแม่นยำ:", "size": "xxs", "color": "#34d399", "weight": "bold", "flex": 2},
                                {"type": "text", "text": "ตำแหน่งดาวจริงตามพิกัดจังหวัดของคุณ", "size": "xxs", "color": "#f8fafc", "flex": 3}
                            ]
                        }
                    ]
                },
                {
                    "type": "text",
                    "text": "💡 กดปุ่มด้านล่างเพื่อดูดวง หรือชวนเพื่อน ๆ มาดูดวงด้วยกันได้เลยครับ 👇",
                    "size": "xxs",
                    "color": "#94a3b8",
                    "wrap": True,
                    "margin": "xs"
                }
            ]
        },
        "footer": {
            "type": "box",
            "layout": "vertical",
            "backgroundColor": "#030712",
            "paddingAll": "14px",
            "spacing": "xs",
            "contents": [
                {
                    "type": "box",
                    "layout": "horizontal",
                    "spacing": "xs",
                    "contents": [
                        {
                            "type": "button",
                            "style": "primary",
                            "color": "#d97706",
                            "height": "sm",
                            "action": {
                                "type": "message",
                                "label": "🌟 สรุปดวงวันนี้",
                                "text": "สรุปดวงประจำวัน"
                            },
                            "flex": 1
                        },
                        {
                            "type": "button",
                            "style": "primary",
                            "color": "#059669",
                            "height": "sm",
                            "action": {
                                "type": "message",
                                "label": "🎰 ขอเลขเด็ด",
                                "text": "ขอเลขเด็ด"
                            },
                            "flex": 1
                        }
                    ]
                },
                {
                    "type": "box",
                    "layout": "horizontal",
                    "spacing": "xs",
                    "contents": [
                        {
                            "type": "button",
                            "style": "secondary",
                            "color": "#1e293b",
                            "height": "sm",
                            "action": {
                                "type": "message",
                                "label": "👕 สีเสื้อมงคล",
                                "text": "สีเสื้อมงคล"
                            },
                            "flex": 1
                        },
                        {
                            "type": "button",
                            "style": "secondary",
                            "color": "#1e293b",
                            "height": "sm",
                            "action": {
                                "type": "uri",
                                "label": "👥 ชวนเพื่อนดูดวง",
                                "uri": "https://line.me/R/nv/recommendOA/@374xcoto"
                            },
                            "flex": 1
                        }
                    ]
                }
            ]
        }
    }

    return {
        "type": "flex",
        "altText": "🍱 พักเที่ยงแล้ว ทานข้าวให้อร่อยนะคร้าบ! อย่าลืมแวะเช็กดวงบ่ายนี้กับน้องหมี PLB 🐻‍❄️✨",
        "contents": bubble,
        "quickReply": {
            "items": [
                {"type": "action", "action": {"type": "message", "label": "🌟 สรุปดวงวันนี้", "text": "สรุปดวงวันนี้"}},
                {"type": "action", "action": {"type": "message", "label": "🎰 ขอเลขเด็ด", "text": "ขอเลขเด็ด"}},
                {"type": "action", "action": {"type": "message", "label": "👕 สีเสื้อมงคล", "text": "สีเสื้อมงคล"}},
                {"type": "action", "action": {"type": "message", "label": "🔮 เลือกหมวด", "text": "เลือกหมวดอยากจะดูหมวดไหน"}},
                {"type": "action", "action": {"type": "uri", "label": "👥 ชวนเพื่อนดูดวง", "uri": "https://line.me/R/nv/recommendOA/@374xcoto"}}
            ]
        }
    }


# ==============================================================================
# RETENTION FEATURES: MORNING ROUTINE, LOTTERY SPECIAL, SIAMSEE, & WALLPAPERS
# ==============================================================================

def build_morning_reminder_flex(web_url: str = "https://plb-horoscope.vercel.app") -> dict:
    """Build refreshing 07:00 AM Morning Routine reminder flex card."""
    web_url = web_url or "https://plb-horoscope.vercel.app"
    now_th = datetime.datetime.utcnow() + datetime.timedelta(hours=7)
    thai_days = ["จันทร์", "อังคาร", "พุธ", "พฤหัสบดี", "ศุกร์", "เสาร์", "อาทิตย์"]
    thai_months = ["", "มกราคม", "กุมภาพันธ์", "มีนาคม", "เมษายน", "พฤษภาคม", "มิถุนายน",
                   "กรกฎาคม", "สิงหาคม", "กันยายน", "ตุลาคม", "พฤศจิกายน", "ธันวาคม"]
    day_name = thai_days[now_th.weekday()]
    date_str = f"วัน{day_name}ที่ {now_th.day} {thai_months[now_th.month]} {now_th.year + 543}"

    bubble = {
        "type": "bubble",
        "size": "mega",
        "hero": {
            "type": "image",
            "url": f"{web_url}/bear_fortune.jpg",
            "size": "full",
            "aspectRatio": "20:13",
            "aspectMode": "cover"
        },
        "header": {
            "type": "box",
            "layout": "vertical",
            "backgroundColor": "#030712",
            "paddingAll": "16px",
            "contents": [
                {
                    "type": "box",
                    "layout": "horizontal",
                    "contents": [
                        {"type": "text", "text": "☀️ อรุณสวัสดิ์รับทรัพย์ยามเช้า 07:00 น.", "weight": "bold", "color": "#fbbf24", "size": "sm", "flex": 1},
                        {"type": "text", "text": "PLB โหราศาสตร์", "color": "#94a3b8", "size": "xxs", "align": "end"}
                    ]
                },
                {"type": "text", "text": f"เปิดดวงเสริมพลังใจ {date_str} ✨", "color": "#e2e8f0", "size": "xs", "margin": "xs"}
            ]
        },
        "body": {
            "type": "box",
            "layout": "vertical",
            "backgroundColor": "#030712",
            "paddingAll": "16px",
            "spacing": "md",
            "contents": [
                {
                    "type": "box",
                    "layout": "vertical",
                    "backgroundColor": "#1e1b4b",
                    "cornerRadius": "12px",
                    "paddingAll": "12px",
                    "borderColor": "#6366f1",
                    "borderWidth": "1px",
                    "contents": [
                        {
                            "type": "text",
                            "text": "ตื่นเช้ามาเติมพลังใจ รับพลังบวกจากดาวศุภเคราะห์วันนี้กันครับ! 🌤️\nเลือกใส่เสื้อสีมงคลก่อนออกจากบ้าน พร้อมเช็กดวงชะตาและฤกษ์เวลาทองของวันนี้ได้เลยน้า 🐻‍❄️✨",
                            "size": "xs",
                            "color": "#e0e7ff",
                            "wrap": True
                        }
                    ]
                },
                {
                    "type": "box",
                    "layout": "vertical",
                    "backgroundColor": "#0f172a",
                    "cornerRadius": "10px",
                    "paddingAll": "10px",
                    "borderColor": "#334155",
                    "borderWidth": "1px",
                    "spacing": "xs",
                    "contents": [
                        {
                            "type": "box",
                            "layout": "horizontal",
                            "contents": [
                                {"type": "text", "text": "👕 สีเสื้อมงคลวันนี้:", "size": "xxs", "color": "#818cf8", "weight": "bold", "flex": 2},
                                {"type": "text", "text": "ใส่ถูกโฉลก เสริมทรัพย์ เสน่ห์ อำนาจ", "size": "xxs", "color": "#f8fafc", "flex": 3}
                            ]
                        },
                        {
                            "type": "box",
                            "layout": "horizontal",
                            "contents": [
                                {"type": "text", "text": "⏰ ฤกษ์นาทีทอง:", "size": "xxs", "color": "#34d399", "weight": "bold", "flex": 2},
                                {"type": "text", "text": "ช่วงเวลาดาวหนุนนำ เหมาะคุยงาน เจรจา", "size": "xxs", "color": "#f8fafc", "flex": 3}
                            ]
                        },
                        {
                            "type": "box",
                            "layout": "horizontal",
                            "contents": [
                                {"type": "text", "text": "🎰 เลขเด่นประจำวัน:", "size": "xxs", "color": "#fbbf24", "weight": "bold", "flex": 2},
                                {"type": "text", "text": "คำนวณตามสูตรมหาทักษาเทวราช", "size": "xxs", "color": "#f8fafc", "flex": 3}
                            ]
                        }
                    ]
                },
                {
                    "type": "box",
                    "layout": "horizontal",
                    "alignItems": "center",
                    "justifyContent": "center",
                    "margin": "xs",
                    "contents": [
                        {"type": "text", "text": "🛡️ เจ้าของแอปไม่บันทึกข้อมูลส่วนตัว • ปลอดภัย 100%", "size": "xxs", "color": "#64748b", "align": "center"}
                    ]
                }
            ]
        },
        "footer": {
            "type": "box",
            "layout": "vertical",
            "backgroundColor": "#030712",
            "paddingAll": "14px",
            "spacing": "xs",
            "contents": [
                {
                    "type": "box",
                    "layout": "horizontal",
                    "spacing": "xs",
                    "contents": [
                        {
                            "type": "button",
                            "style": "primary",
                            "color": "#4f46e5",
                            "height": "sm",
                            "action": {
                                "type": "message",
                                "label": "👕 สีเสื้อมงคล",
                                "text": "สีเสื้อมงคล"
                            },
                            "flex": 1
                        },
                        {
                            "type": "button",
                            "style": "primary",
                            "color": "#d97706",
                            "height": "sm",
                            "action": {
                                "type": "message",
                                "label": "🌟 สรุปดวงวันนี้",
                                "text": "สรุปดวงประจำวัน"
                            },
                            "flex": 1
                        }
                    ]
                },
                {
                    "type": "box",
                    "layout": "horizontal",
                    "spacing": "xs",
                    "contents": [
                        {
                            "type": "button",
                            "style": "secondary",
                            "color": "#065f46",
                            "height": "sm",
                            "action": {
                                "type": "message",
                                "label": "🎰 ขอเลขเด็ด",
                                "text": "ขอเลขเด็ด"
                            },
                            "flex": 1
                        },
                        {
                            "type": "button",
                            "style": "secondary",
                            "color": "#1e293b",
                            "height": "sm",
                            "action": {
                                "type": "message",
                                "label": "🥠 เสี่ยงเซียมซี",
                                "text": "เซียมซี"
                            },
                            "flex": 1
                        }
                    ]
                },
                {
                    "type": "button",
                    "style": "secondary",
                    "color": "#1e293b",
                    "height": "sm",
                    "margin": "xs",
                    "action": {
                        "type": "uri",
                        "label": "👥 ชวนเพื่อนดูดวงยามเช้า",
                        "uri": "https://line.me/R/nv/recommendOA/@374xcoto"
                    }
                }
            ]
        }
    }

    return {
        "type": "flex",
        "altText": f"☀️ อรุณสวัสดิ์ครับ! เช็กสีเสื้อมงคล & ดวงประจำวัน {date_str} กับน้องหมี PLB 🐻‍❄️✨",
        "contents": bubble,
        "quickReply": {
            "items": [
                {"type": "action", "action": {"type": "message", "label": "👕 สีเสื้อมงคล", "text": "สีเสื้อมงคล"}},
                {"type": "action", "action": {"type": "message", "label": "🌟 สรุปดวงวันนี้", "text": "สรุปดวงประจำวัน"}},
                {"type": "action", "action": {"type": "message", "label": "🎰 ขอเลขเด็ด", "text": "ขอเลขเด็ด"}},
                {"type": "action", "action": {"type": "message", "label": "🥠 เสี่ยงเซียมซี", "text": "เซียมซี"}},
                {"type": "action", "action": {"type": "message", "label": "🎁 วอลเปเปอร์", "text": "วอลเปเปอร์"}}
            ]
        }
    }


def build_lottery_special_flex(web_url: str = "https://plb-horoscope.vercel.app") -> dict:
    """Build high-energy Special Edition Lottery Flex Card for 1st & 16th of month."""
    web_url = web_url or "https://plb-horoscope.vercel.app"
    now_th = datetime.datetime.utcnow() + datetime.timedelta(hours=7)
    thai_months = ["", "มกราคม", "กุมภาพันธ์", "มีนาคม", "เมษายน", "พฤษภาคม", "มิถุนายน",
                   "กรกฎาคม", "สิงหาคม", "กันยายน", "ตุลาคม", "พฤศจิกายน", "ธันวาคม"]
    date_str = f"งวดประจำวันที่ {now_th.day} {thai_months[now_th.month]} {now_th.year + 543}"

    bubble = {
        "type": "bubble",
        "size": "mega",
        "hero": {
            "type": "image",
            "url": f"{web_url}/bear_fortune.jpg",
            "size": "full",
            "aspectRatio": "20:13",
            "aspectMode": "cover"
        },
        "header": {
            "type": "box",
            "layout": "vertical",
            "backgroundColor": "#052e16",
            "paddingAll": "16px",
            "contents": [
                {
                    "type": "box",
                    "layout": "horizontal",
                    "contents": [
                        {"type": "text", "text": "🎫 พิเศษ! วันแห่งโชคลาภมหาศาล", "weight": "bold", "color": "#fef08a", "size": "sm", "flex": 1},
                        {"type": "text", "text": "มหาลาภ 1 & 16", "color": "#86efac", "size": "xxs", "align": "end", "weight": "bold"}
                    ]
                },
                {"type": "text", "text": f"เปิดขุมทรัพย์ดาวเศรษฐี {date_str} 💰✨", "color": "#bbf7d0", "size": "xs", "margin": "xs"}
            ]
        },
        "body": {
            "type": "box",
            "layout": "vertical",
            "backgroundColor": "#030712",
            "paddingAll": "16px",
            "spacing": "md",
            "contents": [
                {
                    "type": "box",
                    "layout": "vertical",
                    "backgroundColor": "#14532d",
                    "cornerRadius": "12px",
                    "paddingAll": "12px",
                    "borderColor": "#22c55e",
                    "borderWidth": "1px",
                    "contents": [
                        {
                            "type": "text",
                            "text": "วันนี้วันแห่งความหวังและเศรษฐีใหม่! 🎉\nน้องหมี PLB รวมเลขเทวราช ทิศเปิดทรัพย์ และเคล็ดลับดึงดูดโชคใหญ่ตามตำแหน่งดวงดาวมาให้แล้ว ขอให้เฮง ๆ ปัง ๆ รวย ๆ ถูกรางวัลใหญ่ถ้วนหน้าครับ! 🐻‍❄️💰",
                            "size": "xs",
                            "color": "#f0fdf4",
                            "wrap": True
                        }
                    ]
                },
                {
                    "type": "box",
                    "layout": "vertical",
                    "backgroundColor": "#0f172a",
                    "cornerRadius": "10px",
                    "paddingAll": "10px",
                    "borderColor": "#334155",
                    "borderWidth": "1px",
                    "spacing": "xs",
                    "contents": [
                        {
                            "type": "box",
                            "layout": "horizontal",
                            "contents": [
                                {"type": "text", "text": "🔢 เลขเด่นงวดนี้:", "size": "xxs", "color": "#fbbf24", "weight": "bold", "flex": 2},
                                {"type": "text", "text": "คำนวณตามดาวพระเคราะห์ประจำงวด", "size": "xxs", "color": "#f8fafc", "flex": 3}
                            ]
                        },
                        {
                            "type": "box",
                            "layout": "horizontal",
                            "contents": [
                                {"type": "text", "text": "🧭 ทิศมหาราชรับทรัพย์:", "size": "xxs", "color": "#38bdf8", "weight": "bold", "flex": 2},
                                {"type": "text", "text": "หันหน้ารับพลังโชคลาภก่อนหยิบสลาก", "size": "xxs", "color": "#f8fafc", "flex": 3}
                            ]
                        },
                        {
                            "type": "box",
                            "layout": "horizontal",
                            "contents": [
                                {"type": "text", "text": "⏰ ฤกษ์เวลาเสี่ยงโชค:", "size": "xxs", "color": "#4ade80", "weight": "bold", "flex": 2},
                                {"type": "text", "text": "ช่วงเวลาดาวจันทร์ส่งกระแสการเงิน", "size": "xxs", "color": "#f8fafc", "flex": 3}
                            ]
                        }
                    ]
                },
                {
                    "type": "box",
                    "layout": "vertical",
                    "backgroundColor": "#172554",
                    "cornerRadius": "10px",
                    "paddingAll": "10px",
                    "borderColor": "#3b82f6",
                    "borderWidth": "1px",
                    "contents": [
                        {"type": "text", "text": "💡 คาถาเปิดคลังทรัพย์เสริมโชค:", "size": "xxs", "color": "#93c5fd", "weight": "bold"},
                        {"type": "text", "text": "ตั้งจิตสงบ ตั้งนะโม 3 จบ แล้วสวด 'นะชาลีติ ประสิทธิลาภา' 9 จบ เพื่อเปิดประตูวาสนาและดึงดูดทรัพย์เข้ากระเป๋าครับ ✨", "size": "xxs", "color": "#e0e7ff", "wrap": True, "margin": "xs"}
                    ]
                },
                {
                    "type": "box",
                    "layout": "vertical",
                    "backgroundColor": "#291334",
                    "cornerRadius": "10px",
                    "paddingAll": "10px",
                    "borderColor": "#f43f5e",
                    "borderWidth": "1px",
                    "action": {
                        "type": "message",
                        "text": "สนับสนุนแม่หมอ"
                    },
                    "contents": [
                        {
                            "type": "box",
                            "layout": "horizontal",
                            "alignItems": "center",
                            "contents": [
                                {"type": "text", "text": "💖 แอบกระซิบจากใจน้องหมี:", "size": "xxs", "color": "#fda4af", "weight": "bold", "flex": 1},
                                {"type": "text", "text": "เลี้ยงกาแฟ ☕", "size": "xxs", "color": "#fb7185", "align": "end"}
                            ]
                        },
                        {
                            "type": "text",
                            "text": "ถ้าใครถูกหวยงวดนี้ อย่าลืมแวะมาสนับสนุนแม่หมอนะ 5555 ขอให้เฮง ๆ รวย ๆ ถ้วนหน้าครับ! 🐻‍❄️💸✨",
                            "size": "xxs",
                            "color": "#ffe4e6",
                            "wrap": True,
                            "margin": "xs"
                        }
                    ]
                },
                {
                    "type": "box",
                    "layout": "horizontal",
                    "alignItems": "center",
                    "justifyContent": "center",
                    "margin": "xs",
                    "contents": [
                        {"type": "text", "text": "🛡️ เจ้าของแอปไม่บันทึกข้อมูลส่วนตัว • ปลอดภัย 100%", "size": "xxs", "color": "#64748b", "align": "center"}
                    ]
                }
            ]
        },
        "footer": {
            "type": "box",
            "layout": "vertical",
            "backgroundColor": "#030712",
            "paddingAll": "14px",
            "spacing": "xs",
            "contents": [
                {
                    "type": "box",
                    "layout": "horizontal",
                    "spacing": "xs",
                    "contents": [
                        {
                            "type": "button",
                            "style": "primary",
                            "color": "#059669",
                            "height": "sm",
                            "action": {
                                "type": "message",
                                "label": "🎰 ขอเลขเด็ดงวดนี้",
                                "text": "ขอเลขเด็ด"
                            },
                            "flex": 1
                        },
                        {
                            "type": "button",
                            "style": "primary",
                            "color": "#d97706",
                            "height": "sm",
                            "action": {
                                "type": "message",
                                "label": "🌟 ดูสรุปดวงวันนี้",
                                "text": "สรุปดวงประจำวัน"
                            },
                            "flex": 1
                        }
                    ]
                },
                {
                    "type": "box",
                    "layout": "horizontal",
                    "spacing": "xs",
                    "contents": [
                        {
                            "type": "button",
                            "style": "secondary",
                            "color": "#4338ca",
                            "height": "sm",
                            "action": {
                                "type": "message",
                                "label": "👕 สีเสื้อมงคลเรียกทรัพย์",
                                "text": "สีเสื้อมงคล"
                            },
                            "flex": 1
                        },
                        {
                            "type": "button",
                            "style": "secondary",
                            "color": "#1e293b",
                            "height": "sm",
                            "action": {
                                "type": "message",
                                "label": "🥠 เสี่ยงเซียมซีมหาลาภ",
                                "text": "เซียมซี"
                            },
                            "flex": 1
                        }
                    ]
                },
                {
                    "type": "box",
                    "layout": "horizontal",
                    "spacing": "xs",
                    "margin": "xs",
                    "contents": [
                        {
                            "type": "button",
                            "style": "secondary",
                            "color": "#831843",
                            "height": "sm",
                            "action": {
                                "type": "message",
                                "label": "☕ สนับสนุนแม่หมอ",
                                "text": "สนับสนุนแม่หมอ"
                            },
                            "flex": 1
                        },
                        {
                            "type": "button",
                            "style": "secondary",
                            "color": "#1e293b",
                            "height": "sm",
                            "action": {
                                "type": "uri",
                                "label": "👥 ชวนเพื่อนรับโชค",
                                "uri": "https://line.me/R/nv/recommendOA/@374xcoto"
                            },
                            "flex": 1
                        }
                    ]
                }
            ]
        }
    }

    return {
        "type": "flex",
        "altText": f"🎫 พิเศษวันหวยออก! ถ้าใครถูกหวยอย่าลืมสนับสนุนแม่หมอนะ 5555 เปิดเลขเด็ด {date_str} กับน้องหมี PLB 💰✨",
        "contents": bubble,
        "quickReply": {
            "items": [
                {"type": "action", "action": {"type": "message", "label": "🎰 ขอเลขเด็ด", "text": "ขอเลขเด็ด"}},
                {"type": "action", "action": {"type": "message", "label": "☕ สนับสนุนแม่หมอ", "text": "สนับสนุนแม่หมอ"}},
                {"type": "action", "action": {"type": "message", "label": "👕 สีเสื้อมงคล", "text": "สีเสื้อมงคล"}},
                {"type": "action", "action": {"type": "message", "label": "🌟 สรุปดวงวันนี้", "text": "สรุปดวงประจำวัน"}},
                {"type": "action", "action": {"type": "message", "label": "🥠 เสี่ยงเซียมซี", "text": "เซียมซี"}},
                {"type": "action", "action": {"type": "uri", "label": "👥 ชวนเพื่อนรับโชค", "uri": "https://line.me/R/nv/recommendOA/@374xcoto"}}
            ]
        }
    }


# ==============================================================================
# SIAMSEE DATABASE (99 Authentic Traditional Thai Fortune Stanzas)
# ==============================================================================
try:
    from siamsee_data import SIAMSEE_DATA
except ImportError:
    from api.siamsee_data import SIAMSEE_DATA


def build_siamsee_flex(stick_num: int = None, user: dict = None) -> dict:
    """Build interactive Siamsee Fortune Flex Card with traditional poems & advice (1 to 99)."""
    import random
    if not stick_num or stick_num not in SIAMSEE_DATA:
        stick_num = random.randint(1, 99)

    data = SIAMSEE_DATA[stick_num]
    user_name = user.get("name", "ผู้มีบุญ") if user else "ผู้มีบุญ"

    bubble = {
        "type": "bubble",
        "size": "mega",
        "hero": {
            "type": "image",
            "url": "https://plb-horoscope.vercel.app/bear_fortune.jpg",
            "size": "full",
            "aspectRatio": "20:13",
            "aspectMode": "cover"
        },
        "header": {
            "type": "box",
            "layout": "vertical",
            "backgroundColor": "#1e1b4b",
            "paddingAll": "16px",
            "contents": [
                {
                    "type": "box",
                    "layout": "horizontal",
                    "contents": [
                        {"type": "text", "text": "🥠 เซียมซีพยากรณ์ เทพประทานพร", "weight": "bold", "color": "#fbbf24", "size": "sm", "flex": 1},
                        {"type": "text", "text": "PLB โหราศาสตร์", "color": "#c7d2fe", "size": "xxs", "align": "end"}
                    ]
                },
                {"type": "text", "text": f"เสี่ยงทายเพื่อคุณ {user_name} ✨", "color": "#e0e7ff", "size": "xs", "margin": "xs"}
            ]
        },
        "body": {
            "type": "box",
            "layout": "vertical",
            "backgroundColor": "#030712",
            "paddingAll": "16px",
            "spacing": "md",
            "contents": [
                # Stick Number & Title Header Box
                {
                    "type": "box",
                    "layout": "vertical",
                    "backgroundColor": "#312e81",
                    "cornerRadius": "12px",
                    "paddingAll": "12px",
                    "borderColor": "#818cf8",
                    "borderWidth": "1px",
                    "contents": [
                        {
                            "type": "box",
                            "layout": "horizontal",
                            "contents": [
                                {"type": "text", "text": f"📜 ใบที่ {stick_num}: {data['title']}", "weight": "bold", "size": "sm", "color": "#fef08a", "flex": 1},
                                {"type": "text", "text": data["grade"], "size": "xxs", "color": "#86efac", "align": "end", "weight": "bold"}
                            ]
                        },
                        {
                            "type": "text",
                            "text": data["poem"],
                            "size": "xs",
                            "color": "#f8fafc",
                            "wrap": True,
                            "margin": "sm",
                            "weight": "bold"
                        }
                    ]
                },
                # Predictions across 4 aspects
                {
                    "type": "box",
                    "layout": "vertical",
                    "backgroundColor": "#0f172a",
                    "cornerRadius": "10px",
                    "paddingAll": "10px",
                    "borderColor": "#334155",
                    "borderWidth": "1px",
                    "spacing": "xs",
                    "contents": [
                        {
                            "type": "box",
                            "layout": "horizontal",
                            "contents": [
                                {"type": "text", "text": "💼 การงาน:", "size": "xxs", "color": "#38bdf8", "weight": "bold", "flex": 2},
                                {"type": "text", "text": data["work"], "size": "xxs", "color": "#cbd5e1", "wrap": True, "flex": 5}
                            ]
                        },
                        {
                            "type": "box",
                            "layout": "horizontal",
                            "contents": [
                                {"type": "text", "text": "💰 การเงิน:", "size": "xxs", "color": "#fbbf24", "weight": "bold", "flex": 2},
                                {"type": "text", "text": data["wealth"], "size": "xxs", "color": "#cbd5e1", "wrap": True, "flex": 5}
                            ]
                        },
                        {
                            "type": "box",
                            "layout": "horizontal",
                            "contents": [
                                {"type": "text", "text": "💖 ความรัก:", "size": "xxs", "color": "#f472b6", "weight": "bold", "flex": 2},
                                {"type": "text", "text": data["love"], "size": "xxs", "color": "#cbd5e1", "wrap": True, "flex": 5}
                            ]
                        },
                        {
                            "type": "box",
                            "layout": "horizontal",
                            "contents": [
                                {"type": "text", "text": "🩺 สุขภาพ:", "size": "xxs", "color": "#4ade80", "weight": "bold", "flex": 2},
                                {"type": "text", "text": data["health"], "size": "xxs", "color": "#cbd5e1", "wrap": True, "flex": 5}
                            ]
                        }
                    ]
                },
                # Daily Caution
                {
                    "type": "box",
                    "layout": "vertical",
                    "backgroundColor": "#1e293b",
                    "cornerRadius": "8px",
                    "paddingAll": "8px",
                    "contents": [
                        {"type": "text", "text": "⚠️ ข้อคิดเตือนสติประจำวัน:", "size": "xxs", "color": "#f59e0b", "weight": "bold"},
                        {"type": "text", "text": data["caution"], "size": "xxs", "color": "#cbd5e1", "wrap": True, "margin": "xs"}
                    ]
                },
                {
                    "type": "box",
                    "layout": "horizontal",
                    "alignItems": "center",
                    "justifyContent": "center",
                    "margin": "xs",
                    "contents": [
                        {"type": "text", "text": "🛡️ เจ้าของแอปไม่บันทึกข้อมูลส่วนตัว • ปลอดภัย 100%", "size": "xxs", "color": "#64748b", "align": "center"}
                    ]
                }
            ]
        },
        "footer": {
            "type": "box",
            "layout": "vertical",
            "backgroundColor": "#030712",
            "paddingAll": "14px",
            "spacing": "xs",
            "contents": [
                {
                    "type": "box",
                    "layout": "horizontal",
                    "spacing": "xs",
                    "contents": [
                        {
                            "type": "button",
                            "style": "primary",
                            "color": "#6366f1",
                            "height": "sm",
                            "action": {
                                "type": "message",
                                "label": "🥠 เขย่าใหม่อีกครั้ง",
                                "text": "เซียมซี"
                            },
                            "flex": 1
                        },
                        {
                            "type": "button",
                            "style": "primary",
                            "color": "#d97706",
                            "height": "sm",
                            "action": {
                                "type": "message",
                                "label": "🌟 ดูสรุปดวงวันนี้",
                                "text": "สรุปดวงประจำวัน"
                            },
                            "flex": 1
                        }
                    ]
                },
                {
                    "type": "box",
                    "layout": "horizontal",
                    "spacing": "xs",
                    "contents": [
                        {
                            "type": "button",
                            "style": "secondary",
                            "color": "#1e293b",
                            "height": "sm",
                            "action": {
                                "type": "message",
                                "label": "👕 สีเสื้อมงคล",
                                "text": "สีเสื้อมงคล"
                            },
                            "flex": 1
                        },
                        {
                            "type": "button",
                            "style": "secondary",
                            "color": "#065f46",
                            "height": "sm",
                            "action": {
                                "type": "message",
                                "label": "🎰 ขอเลขเด็ด",
                                "text": "ขอเลขเด็ด"
                            },
                            "flex": 1
                        }
                    ]
                }
            ]
        }
    }

    return {
        "type": "flex",
        "altText": f"🥠 เซียมซีใบที่ {stick_num}: {data['title']} ({data['grade']}) 📜✨",
        "contents": bubble,
        "quickReply": {
            "items": [
                {"type": "action", "action": {"type": "message", "label": "🥠 เขย่าใหม่อีกครั้ง", "text": "เซียมซี"}},
                {"type": "action", "action": {"type": "message", "label": "🌟 สรุปดวงวันนี้", "text": "สรุปดวงประจำวัน"}},
                {"type": "action", "action": {"type": "message", "label": "👕 สีเสื้อมงคล", "text": "สีเสื้อมงคล"}},
                {"type": "action", "action": {"type": "message", "label": "🎰 ขอเลขเด็ด", "text": "ขอเลขเด็ด"}},
                {"type": "action", "action": {"type": "message", "label": "🎁 วอลเปเปอร์", "text": "วอลเปเปอร์"}}
            ]
        }
    }


def build_wallpaper_rewards_flex(user: dict = None, web_url: str = "https://plb-horoscope.vercel.app") -> dict:
    """Build Lucky Mobile Wallpapers Unlock Rewards Flex Card."""
    web_url = web_url or "https://plb-horoscope.vercel.app"
    user = user or {}
    user_name = user.get("name", "ผู้มีวาสนา")
    check_count = int(user.get("check_count", 0))
    streak = int(user.get("streak", 1))

    # Evaluate wallpaper unlock status
    w1_unlocked = check_count >= 7 or streak >= 4
    w2_unlocked = check_count >= 14 or streak >= 7
    w3_unlocked = check_count >= 21 or streak >= 11
    w4_unlocked = check_count >= 50 or streak >= 21

    def make_wall_row(title, req_text, is_unlocked, icon, desc, color):
        status_text = "🔓 ปลดล็อกแล้ว! พร้อมดาวน์โหลด" if is_unlocked else f"🔒 ปลดล็อกเมื่อ {req_text}"
        status_color = "#86efac" if is_unlocked else "#94a3b8"
        return {
            "type": "box",
            "layout": "vertical",
            "backgroundColor": "#06281e" if is_unlocked else "#1e293b",
            "cornerRadius": "8px",
            "paddingAll": "10px",
            "borderColor": color if is_unlocked else "#334155",
            "borderWidth": "1px",
            "margin": "xs",
            "contents": [
                {
                    "type": "box",
                    "layout": "horizontal",
                    "contents": [
                        {"type": "text", "text": f"{icon} {title}", "weight": "bold", "size": "xs", "color": "#f8fafc", "flex": 1},
                        {"type": "text", "text": "✓ สำเร็จ" if is_unlocked else "🔒 ล็อก", "size": "xxs", "color": status_color, "align": "end", "weight": "bold"}
                    ]
                },
                {"type": "text", "text": desc, "size": "xxs", "color": "#cbd5e1", "margin": "xs"},
                {"type": "text", "text": status_text, "size": "xxs", "color": status_color, "margin": "xs", "weight": "bold"}
            ]
        }

    wall_rows = [
        make_wall_row("วอลเปเปอร์มหาเศรษฐีเปิดทางรวย", "เช็กครบ 7 ครั้ง หรือ 4 วันติด", w1_unlocked, "💰", "เสริมโชคลาภ คลังทรัพย์เปิดรับเงินทองไหลมาเทมา", "#10b981"),
        make_wall_row("วอลเปเปอร์เลื่อนขั้นมหาอำนาจบารมี", "เช็กครบ 14 ครั้ง หรือ 7 วันติด", w2_unlocked, "💼", "เสริมการงาน ชนะคู่แข่ง ผู้ใหญ่อุปถัมภ์ค้ำชู", "#3b82f6"),
        make_wall_row("วอลเปเปอร์มหาเสน่ห์เมตตามหานิยม", "เช็กครบ 21 ครั้ง หรือ 11 วันติด", w3_unlocked, "💖", "เสริมความรัก มหาเสน่ห์ คนรักคนเมตตาเอ็นดู", "#ec4899"),
        make_wall_row("วอลเปเปอร์มหาจักรพรรดิ์นพเคราะห์ 9 ทิศ", "เช็กครบ 50 ครั้ง หรือ 21 วันติด", w4_unlocked, "👑", "บารมีขั้นสูงสุด คุ้มครองรอบทิศ สมปรารถนาทุกประการ", "#fbbf24")
    ]

    bubble = {
        "type": "bubble",
        "size": "mega",
        "hero": {
            "type": "image",
            "url": f"{web_url}/bear_wizard.jpg",
            "size": "full",
            "aspectRatio": "20:13",
            "aspectMode": "cover"
        },
        "header": {
            "type": "box",
            "layout": "vertical",
            "backgroundColor": "#030712",
            "paddingAll": "16px",
            "contents": [
                {
                    "type": "box",
                    "layout": "horizontal",
                    "contents": [
                        {"type": "text", "text": "🎁 คลังวอลเปเปอร์สายมูมหาเฮง", "weight": "bold", "color": "#fbbf24", "size": "sm", "flex": 1},
                        {"type": "text", "text": "PLB รางวัลสะสม", "color": "#94a3b8", "size": "xxs", "align": "end"}
                    ]
                },
                {"type": "text", "text": f"ของขวัญมงคลแด่คุณ {user_name} (สถิติ: {check_count} ครั้ง / {streak} วันติด) ✨", "color": "#e2e8f0", "size": "xs", "margin": "xs"}
            ]
        },
        "body": {
            "type": "box",
            "layout": "vertical",
            "backgroundColor": "#030712",
            "paddingAll": "16px",
            "spacing": "xs",
            "contents": [
                {
                    "type": "text",
                    "text": "📱 ยิ่งตรวจดวงต่อเนื่อง ยิ่งปลดล็อกวอลเปเปอร์มือถือมงคลความละเอียดสูงได้ฟรี นำไปตั้งเป็นภาพหน้าจอดูดพลังบวกได้ทุกวันครับ 👇",
                    "size": "xs",
                    "color": "#cbd5e1",
                    "wrap": True,
                    "margin": "xs"
                },
                *wall_rows,
                {
                    "type": "box",
                    "layout": "horizontal",
                    "alignItems": "center",
                    "justifyContent": "center",
                    "margin": "sm",
                    "contents": [
                        {"type": "text", "text": "🛡️ เจ้าของแอปไม่บันทึกข้อมูลส่วนตัว • ข้อมูลอยู่บนเครื่องคุณ 100%", "size": "xxs", "color": "#64748b", "align": "center"}
                    ]
                }
            ]
        },
        "footer": {
            "type": "box",
            "layout": "vertical",
            "backgroundColor": "#030712",
            "paddingAll": "14px",
            "spacing": "xs",
            "contents": [
                {
                    "type": "button",
                    "style": "primary",
                    "color": "#d97706",
                    "height": "sm",
                    "action": {
                        "type": "uri",
                        "label": "📲 เปิดคลังดาวน์โหลดบนมือถือ",
                        "uri": make_liff_url(web_url or "https://plb-horoscope.vercel.app", user, extra_query="#wallpapers")
                    }
                },
                {
                    "type": "box",
                    "layout": "horizontal",
                    "spacing": "xs",
                    "contents": [
                        {
                            "type": "button",
                            "style": "secondary",
                            "color": "#1e293b",
                            "height": "sm",
                            "action": {
                                "type": "message",
                                "label": "📊 สถิติวาสนา",
                                "text": "สถิติ"
                            },
                            "flex": 1
                        },
                        {
                            "type": "button",
                            "style": "secondary",
                            "color": "#1e293b",
                            "height": "sm",
                            "action": {
                                "type": "message",
                                "label": "🌟 ดูดวงวันนี้",
                                "text": "สรุปดวงประจำวัน"
                            },
                            "flex": 1
                        }
                    ]
                }
            ]
        }
    }

    return {
        "type": "flex",
        "altText": f"🎁 คลังวอลเปเปอร์สายมูของคุณ {user_name}: ปลดล็อกความเฮงสู่หน้าจอมือถือ ✨",
        "contents": bubble,
        "quickReply": {
            "items": [
                {"type": "action", "action": {"type": "uri", "label": "📲 ดาวน์โหลดวอลเปเปอร์", "uri": make_liff_url(web_url or "https://plb-horoscope.vercel.app", user, extra_query="#wallpapers")}},
                {"type": "action", "action": {"type": "message", "label": "🌟 สรุปดวงวันนี้", "text": "สรุปดวงประจำวัน"}},
                {"type": "action", "action": {"type": "message", "label": "📊 สถิติดวง", "text": "สถิติ"}},
                {"type": "action", "action": {"type": "message", "label": "🥠 เสี่ยงเซียมซี", "text": "เซียมซี"}}
            ]
        }
    }


def build_synastry_intro_flex(web_url: str = "https://plb-horoscope.vercel.app", user: dict = None) -> dict:
    """Build a romantic, luxury cosmic Flex Message for Astrological Compatibility & Synastry."""
    import urllib.parse
    web_url = web_url or "https://plb-horoscope.vercel.app"
    user_name = user.get("name", "คุณ") if user else "คุณ"
    pb_meta = get_postback_meta(user) if user else ""
    
    synastry_liff_url = make_liff_url(web_url, user, extra_query="#synastry")
    
    # Pre-encoded viral share text for 1-click LINE invite (guaranteed < 950 chars for LINE URI limit)
    invite_text = urllib.parse.quote(
        f"💖 ชวนตรวจดวงสมพงษ์คู่แท้ 4 มิติฟรี ✨\n"
        f"👉 {web_url}/#synastry"
    )
    line_invite_url = f"https://line.me/R/msg/text/?{invite_text}"
    if len(line_invite_url) > 950:
        line_invite_url = f"{web_url}/#synastry"
    
    bubble = {
        "type": "bubble",
        "size": "mega",
        "hero": {
            "type": "image",
            "url": f"{web_url}/bear_love.jpg",
            "size": "full",
            "aspectRatio": "20:13",
            "aspectMode": "cover",
            "action": {
                "type": "uri",
                "uri": synastry_liff_url
            }
        },
        "header": {
            "type": "box",
            "layout": "vertical",
            "backgroundColor": "#030712",
            "paddingAll": "16px",
            "contents": [
                {
                    "type": "box",
                    "layout": "horizontal",
                    "contents": [
                        {"type": "text", "text": "💖 ผูกดวงสมพงษ์ & เนื้อคู่แท้", "weight": "bold", "color": "#fb7185", "size": "md", "flex": 1},
                        {"type": "text", "text": "โหราศาสตร์ไทยโบราณ", "color": "#cbd5e1", "size": "xxs", "align": "end"}
                    ]
                },
                {"type": "text", "text": "วิเคราะห์ความสัมพันธ์ 4 มิติ ลัคนา • ธาตุคู่ • องศาดาวจันทร์", "color": "#94a3b8", "size": "xs", "margin": "xs"}
            ]
        },
        "body": {
            "type": "box",
            "layout": "vertical",
            "backgroundColor": "#090d1a",
            "paddingAll": "16px",
            "spacing": "md",
            "contents": [
                {
                    "type": "text",
                    "text": f"สวัสดีครับคุณ {user_name}! น้องหมีแม่หมอขอพาท่านมาผูกดวงชะตาสมพงษ์ เช็กเกณฑ์บุพเพสันนิวาสและความเข้ากันได้เฉพาะคู่ครับ 🔮",
                    "size": "xs",
                    "color": "#e2e8f0",
                    "wrap": True
                },
                {
                    "type": "box",
                    "layout": "vertical",
                    "backgroundColor": "#131b2e",
                    "cornerRadius": "12px",
                    "paddingAll": "12px",
                    "spacing": "xs",
                    "contents": [
                        {"type": "text", "text": "🌟 4 มิติวิเคราะห์ความสมพงษ์:", "weight": "bold", "size": "xs", "color": "#f43f5e"},
                        {
                            "type": "box",
                            "layout": "horizontal",
                            "contents": [
                                {"type": "text", "text": "❤️ ความรักเสน่หา", "size": "xxs", "color": "#cbd5e1", "flex": 1},
                                {"type": "text", "text": "💰 การเงินร่วมสร้าง", "size": "xxs", "color": "#cbd5e1", "flex": 1}
                            ]
                        },
                        {
                            "type": "box",
                            "layout": "horizontal",
                            "contents": [
                                {"type": "text", "text": "💼 การงานเกื้อหนุน", "size": "xxs", "color": "#cbd5e1", "flex": 1},
                                {"type": "text", "text": "🏡 ครอบครัวมั่นคง", "size": "xxs", "color": "#cbd5e1", "flex": 1}
                            ]
                        }
                    ]
                },
                {
                    "type": "box",
                    "layout": "vertical",
                    "backgroundColor": "#1c1024",
                    "borderColor": "#a855f7",
                    "borderWidth": "1px",
                    "cornerRadius": "10px",
                    "paddingAll": "10px",
                    "contents": [
                        {"type": "text", "text": "✨ รองรับทั้งดูดวงคนรัก, คนคุยแอบชอบ, เพื่อนสนิท และหุ้นส่วนธุรกิจ พร้อมเคล็ดลับทำบุญเสริมวาสนาร่วมชาติ", "size": "xxs", "color": "#d8b4fe", "wrap": True}
                    ]
                },
                {
                    "type": "box",
                    "layout": "vertical",
                    "backgroundColor": "#170f26",
                    "borderColor": "#ec4899",
                    "borderWidth": "1px",
                    "cornerRadius": "10px",
                    "paddingAll": "10px",
                    "contents": [
                        {"type": "text", "text": "💬 ตรวจในแชทนี้ได้ทันที! เพียงพิมพ์:", "weight": "bold", "size": "xxs", "color": "#f472b6"},
                        {"type": "text", "text": "👉 คู่ [วันเกิดอีกฝ่าย]", "size": "xs", "weight": "bold", "color": "#fde047", "margin": "xs"},
                        {"type": "text", "text": "เช่น 'คู่ 14/02/2540 กทม' หรือ 'คู่ 15 พ.ค. 2539 เชียงใหม่'", "size": "xxs", "color": "#cbd5e1", "margin": "xs"},
                        {"type": "text", "text": "(หรือแตะปุ่มตัวอย่างด้านล่างได้เลยครับ 👇)", "size": "xxs", "color": "#94a3b8", "margin": "xs"}
                    ]
                }
            ]
        },
        "footer": {
            "type": "box",
            "layout": "vertical",
            "backgroundColor": "#030712",
            "paddingAll": "14px",
            "spacing": "sm",
            "contents": [
                {
                    "type": "button",
                    "style": "primary",
                    "color": "#e11d48",
                    "height": "sm",
                    "action": {
                        "type": "uri",
                        "label": "💖 ตรวจดวงสมพงษ์บนเว็บทันที",
                        "uri": synastry_liff_url
                    }
                },
                {
                    "type": "button",
                    "style": "secondary",
                    "color": "#1e293b",
                    "height": "sm",
                    "action": {
                        "type": "uri",
                        "label": "📲 ชวนคนรัก / เพื่อนมาตรวจคู่กัน",
                        "uri": line_invite_url
                    }
                }
            ]
        }
    }
    
    return {
        "type": "flex",
        "altText": f"💖 ตรวจดวงสมพงษ์ & ผูกดวงเนื้อคู่แท้ของคุณ {user_name} 🔮",
        "contents": bubble,
        "quickReply": {
            "items": [
                {"type": "action", "action": {"type": "message", "label": "💡 คู่ 14/02/2540 กทม", "text": "คู่ 14/02/2540 กทม"}},
                {"type": "action", "action": {"type": "message", "label": "💡 คู่ 15 พ.ค. 2539", "text": "คู่ 15 พ.ค. 2539 เชียงใหม่"}},
                {"type": "action", "action": {"type": "uri", "label": "🌐 ตรวจบนเว็บ", "uri": synastry_liff_url}},
                {"type": "action", "action": {"type": "message", "label": "🌟 สรุปดวงวันนี้", "text": "สรุปดวงประจำวัน"}}
            ]
        }
    }


def build_synastry_result_flex(user: dict, synastry_res: dict, web_url: str = "https://plb-horoscope.vercel.app") -> dict:
    """Build a stunning, world-class luxury Flex Message displaying complete Astrological Compatibility directly in LINE OA chat."""
    import urllib.parse
    web_url = web_url or "https://plb-horoscope.vercel.app"
    p1 = synastry_res.get("person1", {})
    p2 = synastry_res.get("person2", {})
    scores = synastry_res.get("scores", {})
    overall_score = synastry_res.get("overallScore", 80)
    tier_title = synastry_res.get("tierTitle") or synastry_res.get("tier", {}).get("title", "💖 คู่แท้เกื้อกูล")
    summary_quote = synastry_res.get("summaryQuote", "")
    aspect_title = synastry_res.get("aspectTitle", "")
    aspect_meaning = synastry_res.get("aspectMeaning", "")
    elem_title = synastry_res.get("elementTitle", "")
    elem_meaning = synastry_res.get("elementMeaning", "")
    strengths = synastry_res.get("strengths", [])
    cautions = synastry_res.get("cautions", [])
    lucky_colors = synastry_res.get("luckyColors", [])
    merit_advice = synastry_res.get("meritAdvice", "")

    p1_name = p1.get("name") or "คุณ"
    p2_name = p2.get("name") or "หวานใจ"
    p1_asc = p1.get("ascendant", "เมษ")
    p1_elem = p1.get("element", "ไฟ")
    p2_asc = p2.get("ascendant", "ตุลย์")
    p2_elem = p2.get("element", "ลม")

    # Score color
    score_color = "#f43f5e" if overall_score >= 85 else "#fbbf24" if overall_score >= 75 else "#60a5fa"

    # Pre-encoded viral share text for 1-click LINE invite (guaranteed < 950 chars for LINE URI limit)
    p1_short = str(p1_name)[:12]
    p2_short = str(p2_name)[:12]
    tier_short = str(tier_title)[:18]
    share_msg_raw = f"💖 ผลตรวจดวงสมพงษ์ {p1_short} x {p2_short}: ได้ {overall_score}% ({tier_short}) ✨\n👉 ตรวจคู่ฟรีที่: {web_url}/#synastry"
    share_msg = urllib.parse.quote(share_msg_raw)
    line_share_url = f"https://line.me/R/msg/text/?{share_msg}"
    if len(line_share_url) > 950:
        line_share_url = f"{web_url}/#synastry"
    synastry_liff_url = make_liff_url(web_url, user, extra_query="#synastry")

    def make_dimension_row(label, icon, score_val, bar_color):
        return {
            "type": "box",
            "layout": "vertical",
            "spacing": "xs",
            "contents": [
                {
                    "type": "box",
                    "layout": "horizontal",
                    "contents": [
                        {"type": "text", "text": f"{icon} {label}", "size": "xxs", "color": "#cbd5e1", "flex": 1},
                        {"type": "text", "text": f"{score_val}%", "size": "xxs", "weight": "bold", "color": bar_color, "align": "end"}
                    ]
                },
                {
                    "type": "box",
                    "layout": "vertical",
                    "backgroundColor": "#1e293b",
                    "height": "6px",
                    "cornerRadius": "3px",
                    "contents": [
                        {
                            "type": "box",
                            "layout": "vertical",
                            "backgroundColor": bar_color,
                            "height": "6px",
                            "width": f"{score_val}%",
                            "cornerRadius": "3px",
                            "contents": []
                        }
                    ]
                }
            ]
        }

    love_row = make_dimension_row("ความรักใคร่ เสน่หา", "❤️", scores.get("love", 80), "#f43f5e")
    wealth_row = make_dimension_row("การเงิน & ขุมทรัพย์ร่วม", "💰", scores.get("wealth", 80), "#10b981")
    career_row = make_dimension_row("การงาน & เกื้อกูลบารมี", "💼", scores.get("career", 80), "#38bdf8")
    family_row = make_dimension_row("ครอบครัว & ความมั่นคง", "🏡", scores.get("family", 80), "#fbbf24")

    strength_text = strengths[0] if strengths else "มีคลื่นพลังงานเกื้อกูลกันอย่างอบอุ่น"
    caution_text = cautions[0] if cautions else "หมั่นรับฟังและเว้นระยะให้อภัยกันยามเห็นต่าง"
    lucky_col_text = " • ".join(lucky_colors[:2]) if lucky_colors else "สีชมพู • สีขาวมุก"

    bubble = {
        "type": "bubble",
        "size": "mega",
        "hero": {
            "type": "image",
            "url": f"{web_url}/bear_love.jpg",
            "size": "full",
            "aspectRatio": "20:13",
            "aspectMode": "cover",
            "action": {
                "type": "uri",
                "uri": synastry_liff_url
            }
        },
        "header": {
            "type": "box",
            "layout": "vertical",
            "backgroundColor": "#030712",
            "paddingAll": "14px",
            "contents": [
                {
                    "type": "box",
                    "layout": "horizontal",
                    "contents": [
                        {"type": "text", "text": "💖 ผลตรวจดวงสมพงษ์ & เนื้อคู่แท้", "weight": "bold", "color": "#fb7185", "size": "sm", "flex": 1},
                        {"type": "text", "text": "สุริยยาตร์แท้", "color": "#94a3b8", "size": "xxs", "align": "end"}
                    ]
                },
                {"type": "text", "text": "คำนวณสมผุสลัคนาคู่ • องศาดาวจันทร์ • ธาตุสมพงษ์", "color": "#cbd5e1", "size": "xxs", "margin": "xs"}
            ]
        },
        "body": {
            "type": "box",
            "layout": "vertical",
            "backgroundColor": "#090d1a",
            "paddingAll": "16px",
            "spacing": "md",
            "contents": [
                {
                    "type": "box",
                    "layout": "horizontal",
                    "backgroundColor": "#131b2e",
                    "cornerRadius": "12px",
                    "paddingAll": "10px",
                    "alignItems": "center",
                    "contents": [
                        {
                            "type": "box",
                            "layout": "vertical",
                            "flex": 4,
                            "contents": [
                                {"type": "text", "text": p1_name, "weight": "bold", "color": "#ffffff", "size": "xs", "wrap": True},
                                {"type": "text", "text": f"ลัคนา{p1_asc} ({p1_elem})", "color": "#fb7185", "size": "xxs"}
                            ]
                        },
                        {
                            "type": "text",
                            "text": "💖",
                            "size": "md",
                            "align": "center",
                            "flex": 2
                        },
                        {
                            "type": "box",
                            "layout": "vertical",
                            "flex": 4,
                            "contents": [
                                {"type": "text", "text": p2_name, "weight": "bold", "color": "#ffffff", "size": "xs", "align": "end", "wrap": True},
                                {"type": "text", "text": f"ลัคนา{p2_asc} ({p2_elem})", "color": "#f472b6", "size": "xxs", "align": "end"}
                            ]
                        }
                    ]
                },
                {
                    "type": "box",
                    "layout": "vertical",
                    "backgroundColor": "#111827",
                    "borderColor": "#f43f5e",
                    "borderWidth": "1px",
                    "cornerRadius": "14px",
                    "paddingAll": "14px",
                    "alignItems": "center",
                    "contents": [
                        {"type": "text", "text": f"{overall_score}%", "weight": "bold", "size": "xxl", "color": score_color},
                        {"type": "text", "text": "คะแนนความสมพงษ์", "size": "xxs", "color": "#94a3b8", "margin": "xs"},
                        {"type": "text", "text": tier_title, "weight": "bold", "size": "xs", "color": "#fda4af", "margin": "sm", "wrap": True, "align": "center"},
                        {"type": "text", "text": f'"{summary_quote}"', "size": "xxs", "color": "#cbd5e1", "wrap": True, "align": "center", "margin": "xs"}
                    ]
                },
                {
                    "type": "box",
                    "layout": "vertical",
                    "backgroundColor": "#0f172a",
                    "cornerRadius": "12px",
                    "paddingAll": "12px",
                    "spacing": "sm",
                    "contents": [
                        {"type": "text", "text": "📊 วิเคราะห์ความสัมพันธ์ 4 มิติชีวิต:", "weight": "bold", "size": "xs", "color": "#fbbf24"},
                        love_row,
                        wealth_row,
                        career_row,
                        family_row
                    ]
                },
                {
                    "type": "box",
                    "layout": "vertical",
                    "backgroundColor": "#17122b",
                    "cornerRadius": "10px",
                    "paddingAll": "10px",
                    "spacing": "xs",
                    "contents": [
                        {"type": "text", "text": f"🌟 ภพชะตา: {aspect_title}", "weight": "bold", "size": "xxs", "color": "#c084fc"},
                        {"type": "text", "text": f"• {aspect_meaning}", "size": "xxs", "color": "#cbd5e1", "wrap": True},
                        {"type": "text", "text": f"💫 ธาตุคู่: {elem_title}", "weight": "bold", "size": "xxs", "color": "#f472b6", "margin": "xs"},
                        {"type": "text", "text": f"• {elem_meaning}", "size": "xxs", "color": "#cbd5e1", "wrap": True}
                    ]
                },
                {
                    "type": "box",
                    "layout": "vertical",
                    "backgroundColor": "#0b1f17",
                    "cornerRadius": "10px",
                    "paddingAll": "10px",
                    "contents": [
                        {"type": "text", "text": "✨ จุดเด่นเกื้อกูล:", "weight": "bold", "size": "xxs", "color": "#34d399"},
                        {"type": "text", "text": f"• {strength_text}", "size": "xxs", "color": "#a7f3d0", "wrap": True}
                    ]
                },
                {
                    "type": "box",
                    "layout": "vertical",
                    "backgroundColor": "#291804",
                    "cornerRadius": "10px",
                    "paddingAll": "10px",
                    "contents": [
                        {"type": "text", "text": "⚠️ จุดควรระวัง & แนวทางปรับจูน:", "weight": "bold", "size": "xxs", "color": "#fbbf24"},
                        {"type": "text", "text": f"• {caution_text}", "size": "xxs", "color": "#fde68a", "wrap": True}
                    ]
                },
                {
                    "type": "box",
                    "layout": "vertical",
                    "backgroundColor": "#1e1329",
                    "cornerRadius": "10px",
                    "paddingAll": "10px",
                    "spacing": "xs",
                    "contents": [
                        {"type": "text", "text": f"🎨 สีคู่มงคล: {lucky_col_text}", "size": "xxs", "color": "#f472b6", "weight": "bold"},
                        {"type": "text", "text": f"🪷 ทำบุญร่วมชาติ: {merit_advice}", "size": "xxs", "color": "#cbd5e1", "wrap": True}
                    ]
                }
            ]
        },
        "footer": {
            "type": "box",
            "layout": "vertical",
            "backgroundColor": "#030712",
            "paddingAll": "12px",
            "spacing": "xs",
            "contents": [
                {
                    "type": "button",
                    "style": "primary",
                    "color": "#059669",
                    "height": "sm",
                    "action": {
                        "type": "uri",
                        "label": "📲 ส่งผลตรวจให้คนรักทาง LINE",
                        "uri": line_share_url
                    }
                },
                {
                    "type": "button",
                    "style": "secondary",
                    "color": "#1e293b",
                    "height": "sm",
                    "action": {
                        "type": "uri",
                        "label": "📸 ดูการ์ด Story & เจาะลึกบนเว็บ",
                        "uri": synastry_liff_url
                    }
                }
            ]
        }
    }

    return {
        "type": "flex",
        "altText": f"💖 ผลตรวจดวงสมพงษ์ {p1_name} x {p2_name}: ได้ {overall_score}% ({tier_title}) ✨",
        "contents": bubble,
        "quickReply": {
            "items": [
                {"type": "action", "action": {"type": "message", "label": "💍 ฤกษ์แต่งงาน Top 5", "text": "ฤกษ์แต่งงาน"}},
                {"type": "action", "action": {"type": "message", "label": "💖 ตรวจคู่ใหม่", "text": "คู่ 14/02/2540"}},
                {"type": "action", "action": {"type": "message", "label": "🌟 สรุปดวงวันนี้", "text": "สรุปดวงประจำวัน"}},
                {"type": "action", "action": {"type": "uri", "label": "🌐 ดูฉบับเต็มบนเว็บ", "uri": synastry_liff_url}}
            ]
        }
    }


def build_wedding_muhurta_flex(user: dict, wedding_data: dict, web_url: str = "https://plb-horoscope.vercel.app") -> dict:
    """
    Build a world-class, ultra-luxurious wedding muhurta Flex Message
    displaying Top 5 auspicious wedding dates across 365 days.
    """
    import urllib.parse
    web_url = web_url or "https://plb-horoscope.vercel.app"
    p1_name = wedding_data.get("person1", {}).get("name", "เจ้าบ่าว")
    p2_name = wedding_data.get("person2", {}).get("name", "เจ้าสาว")
    top_dates = wedding_data.get("topDates", [])

    date_boxes = []
    for idx, d in enumerate(top_dates):
        rank = d.get("rank", idx + 1)
        disp_date = d.get("displayDate", "")
        paksha = d.get("paksha", "")
        muhurta_name = d.get("muhurtaCategory", "ฤกษ์มงคล")
        score = d.get("score", 95)
        morning_win = d.get("morningWindow", "09:09 - 10:29 น.")
        blessing = d.get("blessing", "เกื้อกูลความสุขและความเจริญ")
        lucky_col = d.get("luckyColor", "สีชมพู • สีทอง")

        badge_bg = "#f43f5e" if rank == 1 else "#ec4899" if rank == 2 else "#a855f7" if rank == 3 else "#3b82f6"

        box = {
            "type": "box",
            "layout": "vertical",
            "backgroundColor": "#17122b",
            "borderColor": badge_bg,
            "borderWidth": "1px",
            "cornerRadius": "12px",
            "paddingAll": "12px",
            "spacing": "xs",
            "contents": [
                {
                    "type": "box",
                    "layout": "horizontal",
                    "contents": [
                        {
                            "type": "box",
                            "layout": "horizontal",
                            "backgroundColor": badge_bg,
                            "cornerRadius": "6px",
                            "paddingStart": "8px",
                            "paddingEnd": "8px",
                            "paddingTop": "2px",
                            "paddingBottom": "2px",
                            "contents": [
                                {"type": "text", "text": f"👑 ฤกษ์อันดับ {rank}", "size": "xxs", "weight": "bold", "color": "#ffffff"}
                            ]
                        },
                        {
                            "type": "text",
                            "text": f"คะแนน {score}%",
                            "size": "xs",
                            "weight": "bold",
                            "color": "#fbbf24",
                            "align": "end"
                        }
                    ]
                },
                {
                    "type": "text",
                    "text": disp_date,
                    "weight": "bold",
                    "size": "sm",
                    "color": "#ffffff",
                    "margin": "sm"
                },
                {
                    "type": "box",
                    "layout": "horizontal",
                    "spacing": "sm",
                    "margin": "xs",
                    "contents": [
                        {"type": "text", "text": f"🌙 {paksha}", "size": "xxs", "color": "#94a3b8", "flex": 0},
                        {"type": "text", "text": "•", "size": "xxs", "color": "#64748b", "flex": 0},
                        {"type": "text", "text": f"✨ {muhurta_name}", "size": "xxs", "weight": "bold", "color": "#f472b6", "flex": 1}
                    ]
                },
                {
                    "type": "box",
                    "layout": "horizontal",
                    "margin": "xs",
                    "contents": [
                        {"type": "text", "text": f"⏰ สวมแหวน/พิธีเช้า: {morning_win.split('(')[0].strip()}", "size": "xxs", "color": "#cbd5e1"}
                    ]
                },
                {
                    "type": "box",
                    "layout": "horizontal",
                    "margin": "xs",
                    "contents": [
                        {"type": "text", "text": f"🎨 ธีมสีมงคล: {lucky_col}", "size": "xxs", "color": "#fbcfe8"}
                    ]
                },
                {
                    "type": "box",
                    "layout": "horizontal",
                    "margin": "xs",
                    "contents": [
                        {"type": "text", "text": f"💖 {blessing}", "size": "xxs", "color": "#a7f3d0", "wrap": True}
                    ]
                }
            ]
        }
        date_boxes.append(box)

    share_text = urllib.parse.quote(
        f"💍 5 ฤกษ์มงคลสมรส {p1_name[:10]} x {p2_name[:10]} ในรอบ 365 วัน ✨\n"
        f"คัดสรรฤกษ์ดีที่สุด ปลอดกาลกิณีคู่ 100%\n"
        f"👉 ดูรายละเอียดได้ที่: {web_url}/#synastry"
    )
    line_share_url = f"https://line.me/R/msg/text/?{share_text}"
    if len(line_share_url) > 950:
        line_share_url = f"{web_url}/#synastry"

    bubble = {
        "type": "bubble",
        "size": "mega",
        "hero": {
            "type": "image",
            "url": f"{web_url}/bear_love.jpg",
            "size": "full",
            "aspectRatio": "20:13",
            "aspectMode": "cover",
            "action": {
                "type": "uri",
                "uri": f"{web_url}/#synastry"
            }
        },
        "header": {
            "type": "box",
            "layout": "vertical",
            "backgroundColor": "#1a0826",
            "paddingAll": "14px",
            "contents": [
                {
                    "type": "box",
                    "layout": "horizontal",
                    "contents": [
                        {"type": "text", "text": "💍 5 ฤกษ์มงคลสมรสที่ดีที่สุด", "weight": "bold", "color": "#fb7185", "size": "sm", "flex": 1},
                        {"type": "text", "text": "365 วัน", "color": "#fbbf24", "size": "xs", "weight": "bold", "align": "end"}
                    ]
                },
                {
                    "type": "text",
                    "text": f"คู่ชะตา: {p1_name} x {p2_name} • ปลอดกาลกิณีคู่ 100%",
                    "color": "#cbd5e1",
                    "size": "xxs",
                    "margin": "xs"
                }
            ]
        },
        "body": {
            "type": "box",
            "layout": "vertical",
            "backgroundColor": "#090d1a",
            "paddingAll": "14px",
            "spacing": "md",
            "contents": date_boxes
        },
        "footer": {
            "type": "box",
            "layout": "vertical",
            "backgroundColor": "#1a0826",
            "paddingAll": "12px",
            "spacing": "xs",
            "contents": [
                {
                    "type": "button",
                    "style": "primary",
                    "color": "#e11d48",
                    "height": "sm",
                    "action": {
                        "type": "uri",
                        "label": "📲 ส่งฤกษ์แต่งให้คนรักดูใน LINE",
                        "uri": line_share_url
                    }
                },
                {
                    "type": "button",
                    "style": "secondary",
                    "color": "#1e293b",
                    "height": "sm",
                    "action": {
                        "type": "uri",
                        "label": "🌐 ดูการ์ดมงคลและรายละเอียดบนเว็บ",
                        "uri": f"{web_url}/#synastry"
                    }
                }
            ]
        }
    }

    return {
        "type": "flex",
        "altText": f"💍 5 ฤกษ์มงคลสมรสที่ดีที่สุดในรอบ 365 วัน ของ {p1_name} x {p2_name} ✨",
        "contents": bubble,
        "quickReply": {
            "items": [
                {"type": "action", "action": {"type": "message", "label": "💖 ตรวจดวงคู่ใหม่", "text": "คู่ 14/02/2540"}},
                {"type": "action", "action": {"type": "message", "label": "🌟 สรุปดวงวันนี้", "text": "สรุปดวงประจำวัน"}},
                {"type": "action", "action": {"type": "uri", "label": "🌐 ดูบนเว็บ", "uri": f"{web_url}/#synastry"}}
            ]
        }
    }




