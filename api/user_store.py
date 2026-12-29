#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
User Store for LINE OA & Web Thai Astrology App
Handles persistent storage of user birth charts and transit locations.

Storage Hierarchy (Vercel Serverless Optimized):
  1. Standard Redis via REDIS_URL (Vercel Marketplace Redis / Redis Cloud / Upstash TCP)
  2. Upstash Redis / Vercel KV REST API (UPSTASH_REDIS_REST_URL / KV_REST_API_URL)
  3. Fast 5-second per-user in-memory cache (avoids duplicate reads within one webhook turn)
  4. Local JSON / /tmp fallback when no Redis env vars are configured
  5. Optional non-blocking Google Sheets Webhook backup
"""

import json
import os
import time
import datetime
import tempfile
import urllib.request
import urllib.error

try:
    import redis as _redis_pkg
except ImportError:
    _redis_pkg = None

try:
    from world_countries import resolve_country as _resolve_country
except ImportError:
    try:
        from api.world_countries import resolve_country as _resolve_country
    except ImportError:
        _resolve_country = lambda q: None

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TMP_USERS_FILE = os.path.join(tempfile.gettempdir(), "line_users.json")
LOCAL_USERS_FILE = os.path.join(BASE_DIR, "line_users.json")
PARENT_USERS_FILE = os.path.join(os.path.dirname(BASE_DIR), "line_users.json")
DEFAULT_WEBHOOK_URL = "https://script.google.com/macros/s/AKfycbwBA-NdVNPQSC_M-a_dMWinkH1-5zSADD0xxkXJkE42TYIa-fvQNGMrVoq2Yu5zJ1_-6A/exec"

REDIS_KEY_PREFIX = "plb:user:"
REDIS_INDEX_KEY = "plb:users:index"
MEMORY_CACHE_TTL_SEC = 5.0

# In-memory cache & singleton Redis TCP client
_USER_CACHE = {}
_CACHE_TIMESTAMPS = {}
_REDIS_TCP_CLIENT = None
_REDIS_TCP_URL_USED = ""


# ==============================================================================
# 1. STANDARD REDIS TCP/TLS CLIENT (REDIS_URL via redis-py)
# ==============================================================================
def _get_redis_tcp_url() -> str:
    url = (os.environ.get("REDIS_URL") or os.environ.get("KV_URL") or "").strip()
    if not url:
        for k, v in os.environ.items():
            ku = k.upper()
            if (ku.endswith("_REDIS_URL") or ku.endswith("_KV_URL")) and (v.startswith("redis://") or v.startswith("rediss://")):
                url = v.strip()
                break
    return url


def _get_tcp_client():
    global _REDIS_TCP_CLIENT, _REDIS_TCP_URL_USED
    url = _get_redis_tcp_url()
    if not url or _redis_pkg is None:
        return None
    if _REDIS_TCP_CLIENT is not None and _REDIS_TCP_URL_USED == url:
        return _REDIS_TCP_CLIENT
    try:
        kwargs = {
            "decode_responses": True,
            "socket_timeout": 3.0,
            "socket_connect_timeout": 3.0,
            "retry_on_timeout": True
        }
        _REDIS_TCP_CLIENT = _redis_pkg.from_url(url, **kwargs)
        _REDIS_TCP_URL_USED = url
        return _REDIS_TCP_CLIENT
    except Exception as e:
        print(f"[UserStore/RedisTCP] Init error: {e}")
        return None


# ==============================================================================
# 2. UPSTASH REDIS / VERCEL KV REST CLIENT (Pure Stdlib)
# ==============================================================================
def _get_redis_rest_credentials():
    url = (
        os.environ.get("UPSTASH_REDIS_REST_URL")
        or os.environ.get("KV_REST_API_URL")
        or ""
    ).strip().rstrip("/")
    token = (
        os.environ.get("UPSTASH_REDIS_REST_TOKEN")
        or os.environ.get("KV_REST_API_TOKEN")
        or ""
    ).strip()

    if not (url and token):
        for k, v in os.environ.items():
            ku = k.upper()
            if not url and (ku.endswith("_REDIS_REST_URL") or ku.endswith("_KV_REST_API_URL") or ku.endswith("_REST_API_URL")) and v.startswith("http"):
                url = v.strip().rstrip("/")
                prefix = k[: -len("URL")]
                cand_tok = os.environ.get(prefix + "TOKEN") or ""
                if cand_tok:
                    token = cand_tok.strip()
                    break
    return url, token


def _redis_rest_enabled() -> bool:
    url, token = _get_redis_rest_credentials()
    return bool(url and token)


def _redis_enabled() -> bool:
    return bool(_get_tcp_client() is not None or _redis_rest_enabled())


def _redis_rest_cmd(command: list, timeout: float = 3.0):
    url, token = _get_redis_rest_credentials()
    if not url or not token:
        return None
    try:
        data = json.dumps(command, ensure_ascii=False).encode("utf-8")
        req = urllib.request.Request(
            url,
            data=data,
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json; charset=utf-8"
            },
            method="POST"
        )
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = json.loads(resp.read().decode("utf-8"))
            return body.get("result")
    except Exception as e:
        print(f"[UserStore/RedisREST] Command {command[0] if command else ''} error: {e}")
        return None


def _redis_rest_pipeline(commands: list, timeout: float = 3.5):
    url, token = _get_redis_rest_credentials()
    if not url or not token:
        return None
    try:
        data = json.dumps(commands, ensure_ascii=False).encode("utf-8")
        req = urllib.request.Request(
            f"{url}/pipeline",
            data=data,
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json; charset=utf-8"
            },
            method="POST"
        )
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except Exception as e:
        print(f"[UserStore/RedisREST] Pipeline error: {e}")
        return None


# ==============================================================================
# UNIFIED REDIS OPERATIONS (TCP REDIS_URL preferred -> Upstash REST fallback)
# ==============================================================================
def _redis_get_user(line_user_id: str):
    if not line_user_id:
        return None
    key = f"{REDIS_KEY_PREFIX}{line_user_id}"

    # Path A: TCP Redis (REDIS_URL)
    client = _get_tcp_client()
    if client is not None:
        try:
            raw = client.get(key)
            if raw:
                prof = json.loads(raw) if isinstance(raw, str) else raw
                if isinstance(prof, dict):
                    return prof
            return None
        except Exception as e:
            print(f"[UserStore/RedisTCP] GET error: {e}")

    # Path B: Upstash REST
    if _redis_rest_enabled():
        raw = _redis_rest_cmd(["GET", key])
        if raw:
            try:
                prof = json.loads(raw) if isinstance(raw, str) else raw
                if isinstance(prof, dict):
                    return prof
            except Exception as e:
                print(f"[UserStore/RedisREST] JSON parse error: {e}")
    return None


def _redis_set_user(line_user_id: str, profile: dict) -> bool:
    if not line_user_id or not isinstance(profile, dict):
        return False
    key = f"{REDIS_KEY_PREFIX}{line_user_id}"
    payload_str = json.dumps(profile, ensure_ascii=False)

    # Path A: TCP Redis (REDIS_URL)
    client = _get_tcp_client()
    if client is not None:
        try:
            pipe = client.pipeline()
            pipe.set(key, payload_str)
            pipe.sadd(REDIS_INDEX_KEY, line_user_id)
            pipe.execute()
            return True
        except Exception as e:
            print(f"[UserStore/RedisTCP] SET error: {e}")

    # Path B: Upstash REST
    if _redis_rest_enabled():
        res = _redis_rest_pipeline([
            ["SET", key, payload_str],
            ["SADD", REDIS_INDEX_KEY, line_user_id]
        ])
        return res is not None
    return False


def _redis_delete_user(line_user_id: str) -> bool:
    if not line_user_id:
        return False
    key = f"{REDIS_KEY_PREFIX}{line_user_id}"

    client = _get_tcp_client()
    if client is not None:
        try:
            pipe = client.pipeline()
            pipe.delete(key)
            pipe.srem(REDIS_INDEX_KEY, line_user_id)
            pipe.execute()
            return True
        except Exception as e:
            print(f"[UserStore/RedisTCP] DEL error: {e}")

    if _redis_rest_enabled():
        res = _redis_rest_pipeline([
            ["DEL", key],
            ["SREM", REDIS_INDEX_KEY, line_user_id]
        ])
        return res is not None
    return False


def get_storage_status() -> dict:
    """Diagnostic health check for persistent storage (used by /api/storage-status)."""
    detected_keys = sorted([
        k for k in os.environ.keys()
        if any(tag in k.upper() for tag in ("REDIS", "UPSTASH", "KV_"))
    ])

    # Check TCP Redis (REDIS_URL)
    tcp_url = _get_redis_tcp_url()
    if tcp_url:
        if _redis_pkg is None:
            return {
                "storage": "redis_tcp",
                "persistent": False,
                "connected": False,
                "detected_env_keys": detected_keys,
                "error": "redis Python package not installed"
            }
        client = _get_tcp_client()
        if client is not None:
            try:
                pong = client.ping()
                user_count = client.scard(REDIS_INDEX_KEY)
                return {
                    "storage": "redis_tcp",
                    "persistent": True,
                    "connected": bool(pong),
                    "ping": "PONG" if pong else str(pong),
                    "registered_users": int(user_count or 0),
                    "detected_env_keys": detected_keys
                }
            except Exception as e:
                return {
                    "storage": "redis_tcp",
                    "persistent": False,
                    "connected": False,
                    "detected_env_keys": detected_keys,
                    "error": str(e)
                }

    # Check Upstash REST
    if _redis_rest_enabled():
        res = _redis_rest_pipeline([
            ["PING"],
            ["SCARD", REDIS_INDEX_KEY]
        ])
        if isinstance(res, list) and len(res) >= 2:
            ping_val = res[0].get("result")
            user_count = res[1].get("result", 0)
            return {
                "storage": "upstash_redis_rest",
                "persistent": True,
                "connected": (ping_val == "PONG"),
                "ping": ping_val,
                "registered_users": user_count,
                "detected_env_keys": detected_keys
            }
        return {
            "storage": "upstash_redis_rest",
            "persistent": False,
            "connected": False,
            "detected_env_keys": detected_keys,
            "error": "Could not reach Upstash Redis REST endpoint."
        }

    return {
        "storage": "local_ephemeral_fallback",
        "persistent": False,
        "connected": False,
        "detected_env_keys": detected_keys,
        "hint": "กรุณาเชื่อมต่อ Redis บน Vercel (Storage -> Redis) เพื่อให้จำดวง User ถาวร 100%"
    }


# ==============================================================================
# LOCAL FILE CACHE FALLBACK (For local dev & offline resilience)
# ==============================================================================
def _load_cache():
    global _USER_CACHE
    for fpath in [LOCAL_USERS_FILE, PARENT_USERS_FILE, TMP_USERS_FILE]:
        if os.path.exists(fpath):
            try:
                with open(fpath, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    if isinstance(data, dict):
                        for uid, prof in data.items():
                            if uid in _USER_CACHE:
                                existing_cc = _USER_CACHE[uid].get("check_count", 0)
                                new_cc = prof.get("check_count", 0)
                                if new_cc > existing_cc:
                                    _USER_CACHE[uid] = prof
                                else:
                                    for k, v in prof.items():
                                        if k not in ["check_count", "streak", "last_check_date", "history"] and v:
                                            _USER_CACHE[uid][k] = v
                            else:
                                _USER_CACHE[uid] = prof
            except Exception:
                pass
    return _USER_CACHE


def _save_cache():
    for fpath in [TMP_USERS_FILE, LOCAL_USERS_FILE]:
        try:
            with open(fpath, "w", encoding="utf-8") as f:
                json.dump(_USER_CACHE, f, ensure_ascii=False, indent=2)
        except Exception:
            pass


_load_cache()


# ==============================================================================
# PUBLIC USER STORE API
# ==============================================================================
def get_user(line_user_id: str, force_remote: bool = False):
    """Retrieve user birth profile and transit location by LINE User ID (Redis first)."""
    if not line_user_id:
        return None

    now_ts = time.time()
    cached = _USER_CACHE.get(line_user_id)
    cached_ts = _CACHE_TIMESTAMPS.get(line_user_id, 0.0)

    if (
        not force_remote
        and cached
        and cached.get("registered", False)
        and (now_ts - cached_ts) < MEMORY_CACHE_TTL_SEC
    ):
        return cached

    if _redis_enabled():
        remote_prof = _redis_get_user(line_user_id)
        if remote_prof:
            _USER_CACHE[line_user_id] = remote_prof
            _CACHE_TIMESTAMPS[line_user_id] = now_ts
            return remote_prof

    if line_user_id not in _USER_CACHE:
        _load_cache()
    return _USER_CACHE.get(line_user_id)


def get_rank_title(check_count: int = 1, streak: int = 1, xp: int = 0) -> dict:
    """Get playful astrological rank and badges based on XP, check count & streak (7 Tiers)."""
    if xp >= 1200 or check_count >= 50 or streak >= 21:
        return {
            "tier": 7,
            "title": "👑 มหาจักรพรรดิ์สายมู",
            "badge": "ระดับ 7 • เกณฑ์วาสนาสูงสุด 👑",
            "color": "#fbbf24",
            "perk": "เกียรติยศสูงสุดแห่งจักรวาล PLB สถิติของคุณอยู่ในกลุ่มท็อป 1% ผู้อยู่เหนือกระแสดาวชะตาอย่างแท้จริง ✨"
        }
    elif xp >= 800 or check_count >= 35 or streak >= 15:
        return {
            "tier": 6,
            "title": "💎 เทพพยากรณ์จักรวาล",
            "badge": "ระดับ 6 • วิสุทธิญาณ 💎",
            "color": "#60a5fa",
            "perk": "เกณฑ์วาสนาอยู่ในกลุ่มท็อป 3% ดึงดูดพลังมงคลและหยั่งรู้จังหวะโชคชะตาได้อย่างแม่นยำ 🔮"
        }
    elif xp >= 500 or check_count >= 21 or streak >= 11:
        return {
            "tier": 5,
            "title": "🛡️ ปรมาจารย์ค้ำดวง",
            "badge": "ระดับ 5 • เหนือดวงชะตา 🛡️",
            "color": "#f472b6",
            "perk": "สถิติสะท้อนความสม่ำเสมอ พลังดวงชะตาเข้มแข็ง เกณฑ์ร้ายกลับกลายเป็นดีอย่างอัศจรรย์ ✨"
        }
    elif xp >= 300 or check_count >= 14 or streak >= 7:
        return {
            "tier": 4,
            "title": "🔮 ศิษย์เอกแม่หมอ PLB",
            "badge": "ระดับ 4 • ขั้นสูง 🔮",
            "color": "#c084fc",
            "perk": "ตรวจดวงสม่ำเสมอ ดาวพฤหัสบดีเริ่มคุ้มครองชะตา มั่นใจในทุกการตัดสินใจสำคัญ 🌟"
        }
    elif xp >= 150 or check_count >= 7 or streak >= 4:
        return {
            "tier": 3,
            "title": "🌟 ผู้หยั่งรู้กระแสดวง",
            "badge": "ระดับ 3 • หยั่งรู้ทิศทาง 🌟",
            "color": "#34d399",
            "perk": "เริ่มกุมจังหวะชีวิตได้คล่องแคล่ว โชคลาภเปิดรับอย่างเด่นชัด เช็กต่อเนื่องเพื่อก้าวสู่ระดับ 4!"
        }
    elif xp >= 50 or check_count >= 3 or streak >= 2:
        return {
            "tier": 2,
            "title": "⚡ นักสำรวจดวงชะตา",
            "badge": "ระดับ 2 • จุดประกายโชค ⚡",
            "color": "#38bdf8",
            "perk": "เริ่มจับทางกระแสดาวได้ดีเยี่ยม เช็กต่อเนื่องทุกวันเพื่อสะสมแต้มวาสนาสู่ขั้นถัดไป!"
        }
    else:
        return {
            "tier": 1,
            "title": "🌱 ผู้เริ่มต้นสู่ดวงดาว",
            "badge": "ระดับ 1 • สมาชิกใหม่ 🌱",
            "color": "#94a3b8",
            "perk": "ก้าวแรกแห่งการเปิดดวงชะตา ขอต้อนรับสู่จักรวาล PLB โหราศาสตร์ครับ ✨"
        }


def save_user(line_user_id: str, data: dict):
    """Save or update user profile permanently in Redis + local cache."""
    if not line_user_id:
        return False
    
    now = datetime.datetime.now().isoformat()
    existing = get_user(line_user_id, force_remote=True) or {}
    
    try:
        incoming_cc = int(data.get("check_count") or data.get("cc") or 0)
    except (ValueError, TypeError):
        incoming_cc = 0
    existing_cc = int(existing.get("check_count", 0))
    final_cc = max(incoming_cc, existing_cc)
    
    try:
        incoming_st = int(data.get("streak") or data.get("st") or 1)
    except (ValueError, TypeError):
        incoming_st = 1
    existing_st = int(existing.get("streak", 1))
    final_st = max(incoming_st, existing_st)

    try:
        incoming_xp = int(data.get("xp") or 0)
    except (ValueError, TypeError):
        incoming_xp = 0
    existing_xp = int(existing.get("xp", 0))
    final_xp = max(incoming_xp, existing_xp)
    
    final_ld = data.get("last_check_date") or data.get("ld") or existing.get("last_check_date", "")
    rank_info = get_rank_title(final_cc if final_cc > 0 else 1, final_st, final_xp)
    
    birth_prov = (
        data.get("birth_province")
        or data.get("province")
        or data.get("p")
        or existing.get("birth_province", "กรุงเทพมหานคร")
    )
    birth_dist = (
        data.get("birth_district")
        or data.get("district")
        or existing.get("birth_district")
        or ("พระนคร" if birth_prov == "กรุงเทพมหานคร" else f"อำเภอเมือง{birth_prov}")
    )
    transit_prov = (
        data.get("transit_province")
        or data.get("transitProvince")
        or data.get("transit_country")
        or data.get("transitCountry")
        or data.get("tp")
        or existing.get("transit_province")
        or birth_prov
    )
    matched_country = _resolve_country(transit_prov)
    transit_is_abroad = bool(matched_country)
    if matched_country:
        transit_prov = matched_country["th"]
        default_transit_dist = f"{matched_country['capital']} ({matched_country['en']})"
    else:
        default_transit_dist = "พระนคร" if transit_prov == "กรุงเทพมหานคร" else f"อำเภอเมือง{transit_prov}"

    raw_transit_dist = (
        data.get("transit_district")
        or data.get("transitDistrict")
        or ("" if transit_is_abroad else existing.get("transit_district"))
        or default_transit_dist
    )
    if transit_is_abroad and (not raw_transit_dist or str(raw_transit_dist).startswith("อำเภอเมือง")):
        transit_dist = default_transit_dist
    else:
        transit_dist = raw_transit_dist

    updated_profile = {
        "line_user_id": line_user_id,
        "name": data.get("name") or data.get("n") or existing.get("name") or "ผู้ใช้",
        "birth_date": data.get("birth_date") or data.get("birthDate") or data.get("b") or existing.get("birth_date", "1995-08-12"),
        "birth_time": data.get("birth_time") or data.get("birthTime") or data.get("t") or existing.get("birth_time", "08:30"),
        "birth_province": birth_prov,
        "birth_district": birth_dist,
        "calc_method": data.get("calc_method") or data.get("calcMethod") or existing.get("calc_method", "suriyayatra"),
        "transit_province": transit_prov,
        "transit_district": transit_dist,
        "transit_is_abroad": transit_is_abroad,
        "registered": True,
        "check_count": final_cc if final_cc > 0 else 1,
        "streak": final_st,
        "xp": final_xp,
        "level": rank_info["tier"],
        "last_check_date": final_ld,
        "history": existing.get("history") or data.get("history") or [],
        "last_partner": data.get("last_partner") or existing.get("last_partner"),
        "created_at": existing.get("created_at", now),
        "updated_at": now
    }
    
    _USER_CACHE[line_user_id] = updated_profile
    _CACHE_TIMESTAMPS[line_user_id] = time.time()
    _save_cache()

    _redis_set_user(line_user_id, updated_profile)
    _sync_to_google_sheet("register", updated_profile)
    return updated_profile


def delete_user(line_user_id: str) -> bool:
    """Permanently delete a user's saved birth profile from Redis & cache (PDPA right-to-delete)."""
    if not line_user_id:
        return False
    _USER_CACHE.pop(line_user_id, None)
    _CACHE_TIMESTAMPS.pop(line_user_id, None)
    _save_cache()
    _redis_delete_user(line_user_id)
    return True


def record_user_check(line_user_id: str, daily_score: int = 80):
    """Increment user check/message count, record streak, xp, and daily score history."""
    if not line_user_id:
        return None
    user = get_user(line_user_id)
    now_th = datetime.datetime.utcnow() + datetime.timedelta(hours=7)
    today_str = now_th.strftime("%Y-%m-%d")
    
    if not user:
        user = {
            "line_user_id": line_user_id,
            "name": "ผู้ใช้",
            "registered": False,
            "check_count": 0,
            "streak": 1,
            "xp": 5,
            "level": 1,
            "last_check_date": today_str,
            "history": [],
            "created_at": now_th.isoformat()
        }
    
    user["check_count"] = user.get("check_count", 0) + 1
    user["xp"] = user.get("xp", 0) + 5
    last_date = user.get("last_check_date", "")
    current_streak = user.get("streak", 1)
    
    if last_date == today_str:
        pass
    elif last_date:
        try:
            last_dt = datetime.datetime.strptime(last_date, "%Y-%m-%d")
            diff = (now_th.date() - last_dt.date()).days
            if diff == 1:
                current_streak += 1
            elif diff > 1:
                current_streak = 1
        except Exception:
            current_streak = 1
    else:
        current_streak = 1
        
    user["streak"] = current_streak
    user["last_check_date"] = today_str
    
    rank_info = get_rank_title(user.get("check_count", 1), user.get("streak", 1), user.get("xp", 0))
    user["level"] = rank_info["tier"]
    
    history = user.get("history", [])
    if daily_score:
        history.append({
            "date": today_str,
            "score": daily_score,
            "time": now_th.strftime("%H:%M")
        })
    user["history"] = history[-14:]
    
    _USER_CACHE[line_user_id] = user
    _CACHE_TIMESTAMPS[line_user_id] = time.time()
    _save_cache()

    if user.get("registered", False):
        _redis_set_user(line_user_id, user)
        _sync_to_google_sheet("check_stats", user)
    return user


def update_transit_location(line_user_id: str, transit_province: str, transit_district: str = ""):
    """Update current transit location (Thai province or worldwide country) and persist to Redis."""
    matched_country = _resolve_country(transit_province)
    is_abroad = bool(matched_country)
    if matched_country:
        transit_province = matched_country["th"]
        default_dist = f"{matched_country['capital']} ({matched_country['en']})"
        if not transit_district or str(transit_district).startswith("อำเภอเมือง"):
            transit_district = default_dist
    else:
        default_dist = "พระนคร" if transit_province == "กรุงเทพมหานคร" else f"อำเภอเมือง{transit_province}"
        transit_district = transit_district or default_dist

    user = get_user(line_user_id, force_remote=True)
    if not user:
        return save_user(line_user_id, {
            "transit_province": transit_province,
            "transit_district": transit_district,
            "transit_is_abroad": is_abroad
        })
    
    now = datetime.datetime.now().isoformat()
    user["transit_province"] = transit_province
    user["transit_district"] = transit_district
    user["transit_is_abroad"] = is_abroad
    user["updated_at"] = now
    
    _USER_CACHE[line_user_id] = user
    _CACHE_TIMESTAMPS[line_user_id] = time.time()
    _save_cache()
    _redis_set_user(line_user_id, user)
    _sync_to_google_sheet("update_transit", user)
    return user


def _sync_to_google_sheet(action_type: str, data: dict):
    """Optionally sync user registration or update to Google Sheets Webhook asynchronously."""
    def _do_sync():
        webhook_url = os.environ.get("GOOGLE_SHEETS_WEBHOOK_URL") or DEFAULT_WEBHOOK_URL
        if not webhook_url:
            return
        
        payload = {
            "action": f"line_user_{action_type}",
            "timestamp": datetime.datetime.now().isoformat(),
            **data
        }
        
        try:
            req = urllib.request.Request(
                webhook_url,
                data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
                headers={"Content-Type": "application/json; charset=utf-8", "User-Agent": "PLB-LineBot"}
            )
            urllib.request.urlopen(req, timeout=4)
        except Exception as e:
            print(f"Sync to Google Sheet notice: {e}")

    import threading
    threading.Thread(target=_do_sync, daemon=True).start()


def get_all_users() -> dict:
    """Return dictionary of all registered users (merges Redis + local cache)."""
    _load_cache()

    client = _get_tcp_client()
    if client is not None:
        try:
            uids = list(client.smembers(REDIS_INDEX_KEY) or [])
            if uids:
                keys = [f"{REDIS_KEY_PREFIX}{uid}" for uid in uids if uid]
                vals = client.mget(keys)
                for uid, raw in zip(uids, vals):
                    if raw:
                        try:
                            prof = json.loads(raw) if isinstance(raw, str) else raw
                            if isinstance(prof, dict):
                                _USER_CACHE[uid] = prof
                        except Exception:
                            pass
            return dict(_USER_CACHE)
        except Exception as e:
            print(f"[UserStore/RedisTCP] get_all_users error: {e}")

    if _redis_rest_enabled():
        uids = _redis_rest_cmd(["SMEMBERS", REDIS_INDEX_KEY])
        if isinstance(uids, list) and uids:
            keys = [f"{REDIS_KEY_PREFIX}{uid}" for uid in uids if uid]
            if keys:
                vals = _redis_rest_cmd(["MGET"] + keys)
                if isinstance(vals, list):
                    for uid, raw in zip(uids, vals):
                        if raw:
                            try:
                                prof = json.loads(raw) if isinstance(raw, str) else raw
                                if isinstance(prof, dict):
                                    _USER_CACHE[uid] = prof
                            except Exception:
                                pass
    return dict(_USER_CACHE)
