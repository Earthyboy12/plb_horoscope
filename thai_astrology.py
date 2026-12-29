# Thai Astrology Core Calculation Engine in Python (Pure Standard Library - Zero Dependencies)
import math
import datetime
import re
from detailed_forecast import synthesize_detailed_categories, synthesize_detailed_lucky
try:
    from world_countries import WORLD_COUNTRIES, COUNTRIES_BY_TH, resolve_country, format_tz_label
except ImportError:
    from api.world_countries import WORLD_COUNTRIES, COUNTRIES_BY_TH, resolve_country, format_tz_label

DEG2RAD = math.pi / 180.0
RAD2DEG = 180.0 / math.pi

def sin_d(deg):
    return math.sin(deg * DEG2RAD)

def cos_d(deg):
    return math.cos(deg * DEG2RAD)

def normalize_degrees(deg):
    d = deg % 360.0
    if d < 0:
        d += 360.0
    return d

def date_to_julian_day(year, month, day, hour=0, minute=0, second=0):
    d = day + (hour + minute / 60.0 + second / 3600.0) / 24.0
    if month <= 2:
        year -= 1
        month += 12
    A = math.floor(year / 100)
    B = 2 - A + math.floor(A / 4)
    return math.floor(365.25 * (year + 4716)) + math.floor(30.6001 * (month + 1)) + d + B - 1524.5

def get_lahiri_ayanamsa(jd):
    T = (jd - 2451545.0) / 36525.0
    return 23.857092 + 1.396042 * T - 0.000308 * T * T

def degree_to_sign_detail(deg):
    normalized = normalize_degrees(deg)
    sign_id = int(normalized // 30)
    sign_deg_float = normalized - sign_id * 30.0
    sign_deg = int(sign_deg_float)
    arc_min = int((sign_deg_float - sign_deg) * 60.0)
    return {
        "signId": sign_id,
        "signDegree": sign_deg,
        "arcMinutes": arc_min,
        "totalDegree": normalized
    }

ZODIAC_SIGNS = {
    0: {"id": 0, "thaiName": "เมษ", "engName": "Aries", "symbol": "♈", "rulerPlanet": 3, "element": "ไฟ"},
    1: {"id": 1, "thaiName": "พฤษภ", "engName": "Taurus", "symbol": "♉", "rulerPlanet": 6, "element": "ดิน"},
    2: {"id": 2, "thaiName": "เมถุน", "engName": "Gemini", "symbol": "♊", "rulerPlanet": 4, "element": "ลม"},
    3: {"id": 3, "thaiName": "กรกฎ", "engName": "Cancer", "symbol": "♋", "rulerPlanet": 2, "element": "น้ำ"},
    4: {"id": 4, "thaiName": "สิงห์", "engName": "Leo", "symbol": "♌", "rulerPlanet": 1, "element": "ไฟ"},
    5: {"id": 5, "thaiName": "กันย์", "engName": "Virgo", "symbol": "♍", "rulerPlanet": 4, "element": "ดิน"},
    6: {"id": 6, "thaiName": "ตุลย์", "engName": "Libra", "symbol": "♎", "rulerPlanet": 6, "element": "ลม"},
    7: {"id": 7, "thaiName": "พิจิก", "engName": "Scorpio", "symbol": "♏", "rulerPlanet": 3, "element": "น้ำ"},
    8: {"id": 8, "thaiName": "ธนู", "engName": "Sagittarius", "symbol": "♐", "rulerPlanet": 5, "element": "ไฟ"},
    9: {"id": 9, "thaiName": "มังกร", "engName": "Capricorn", "symbol": "♑", "rulerPlanet": 7, "element": "ดิน"},
    10: {"id": 10, "thaiName": "กุมภ์", "engName": "Aquarius", "symbol": "♒", "rulerPlanet": 8, "element": "ลม"},
    11: {"id": 11, "thaiName": "มีน", "engName": "Pisces", "symbol": "♓", "rulerPlanet": 5, "element": "น้ำ"},
}

PLANETS_META = {
    1: {"id": 1, "symbol": "๑", "name": "อาทิตย์", "keyword": "ยศศักดิ์ เกียรติยศ ผู้นำ"},
    2: {"id": 2, "symbol": "๒", "name": "จันทร์", "keyword": "เสน่ห์ อารมณ์ ความอ่อนโยน จิตใจ"},
    3: {"id": 3, "symbol": "๓", "name": "อังคาร", "keyword": "กล้าหาญ ขยันขันแข็ง การแข่งขัน"},
    4: {"id": 4, "symbol": "๔", "name": "พุธ", "keyword": "เจรจา ไหวพริบ ค้าขาย การสื่อสาร"},
    5: {"id": 5, "symbol": "๕", "name": "พฤหัสบดี", "keyword": "ปัญญา คุณธรรม ผู้ใหญ่ช่วยเหลือ โชคลาภ"},
    6: {"id": 6, "symbol": "๖", "name": "ศุกร์", "keyword": "การเงิน ความรัก โภคทรัพย์ ความสุข"},
    7: {"id": 7, "symbol": "๗", "name": "เสาร์", "keyword": "ความอดทน ภาระหน้าที่ สิ่งเก่าแก่"},
    8: {"id": 8, "symbol": "๘", "name": "ราหู", "keyword": "ลุ่มหลง เสี่ยงโชค ต่างแดน พลิกแพลง"},
    9: {"id": 9, "symbol": "๙", "name": "เกตุ", "keyword": "สิ่งศักดิ์สิทธิ์ ลางสังหรณ์ โชคประหลาด"},
    0: {"id": 0, "symbol": "๐", "name": "มฤตยู", "keyword": "การเปลี่ยนแปลงฉับพลัน นวัตกรรม เทคโนโลยี"}
}

BHAVAS_LIST = [
    {"id": 1, "name": "ตนุ", "meaning": "ตัวตน จิตใจ ร่างกาย สุขภาพโดยรวม"},
    {"id": 2, "name": "กดุมภะ", "meaning": "ทรัพย์สิน เงินทอง รายได้ สภาพคล่อง"},
    {"id": 3, "name": "สหัชชะ", "meaning": "เพื่อนฝูง สังคม การติดต่อสื่อสาร การเดินทางใกล้"},
    {"id": 4, "name": "พันธุ", "meaning": "ครอบครัว บ้าน ยานพาหนะ ความมั่นคง"},
    {"id": 5, "name": "ปุตตะ", "meaning": "บริวาร ลูกน้อง โครงการใหม่ โชคเสี่ยง"},
    {"id": 6, "name": "อริ", "meaning": "อุปสรรค ปัญหา หนี้สิน ศัตรู โรคภัย"},
    {"id": 7, "name": "ปัตนิ", "meaning": "คู่ครอง หุ้นส่วน คู่ค้า คนรัก"},
    {"id": 8, "name": "มรณะ", "meaning": "การเปลี่ยนแปลง การสูญเสีย มรดก สิ่งเร้นลับ"},
    {"id": 9, "name": "ศุภะ", "meaning": "ความเจริญก้าวหน้า ความสำเร็จ ผู้ใหญ่อุปถัมภ์"},
    {"id": 10, "name": "กัมมะ", "meaning": "การงาน อาชีพ หน้าที่ความรับผิดชอบ"},
    {"id": 11, "name": "ลาภะ", "meaning": "โชคลาภ ผลประโยชน์ ความสำเร็จ มิตรภาพ"},
    {"id": 12, "name": "วินาศ", "meaning": "ความลับ ความสูญเสียที่ไม่คาดคิด ปลีกวิเวก"}
]

# อันโตนาทีสามัญตามคัมภีร์สุริยยาตร์ (หน่วยเป็นนาทีสากล รวม 1,440 นาที = 24 ชม.)
ANTONA_TI_SAMANYA = [
    120, # 0 เมษ
    96,  # 1 พฤษภ
    72,  # 2 เมถุน
    120, # 3 กรกฎ
    144, # 4 สิงห์
    168, # 5 กันย์
    168, # 6 ตุลย์
    144, # 7 พิจิก
    120, # 8 ธนู
    72,  # 9 มังกร
    96,  # 10 กุมภ์
    120  # 11 มีน
]

# Database of Bangkok Districts (50 เขต) with exact coordinates for Local Mean Time (LMT) calculation
BANGKOK_DISTRICTS = {
    "พระนคร": {"lat": 13.7644, "lng": 100.4990},
    "ดุสิต": {"lat": 13.7769, "lng": 100.5209},
    "หนองจอก": {"lat": 13.8557, "lng": 100.8655},
    "บางรัก": {"lat": 13.7307, "lng": 100.5238},
    "บางเขน": {"lat": 13.8741, "lng": 100.5983},
    "บางกะปิ": {"lat": 13.7658, "lng": 100.6439},
    "ปทุมวัน": {"lat": 13.7444, "lng": 100.5319},
    "ป้อมปราบศัตรูพ่าย": {"lat": 13.7581, "lng": 100.5108},
    "พระโขนง": {"lat": 13.7022, "lng": 100.6033},
    "มีนบุรี": {"lat": 13.8139, "lng": 100.7483},
    "ลาดกระบัง": {"lat": 13.7239, "lng": 100.7819},
    "ยานนาวา": {"lat": 13.6972, "lng": 100.5336},
    "สัมพันธวงศ์": {"lat": 13.7381, "lng": 100.5097},
    "พญาไท": {"lat": 13.7803, "lng": 100.5408},
    "ธนบุรี": {"lat": 13.7258, "lng": 100.4858},
    "บางกอกใหญ่": {"lat": 13.7228, "lng": 100.4744},
    "ห้วยขวาง": {"lat": 13.7781, "lng": 100.5786},
    "คลองสาน": {"lat": 13.7303, "lng": 100.5069},
    "ตลิ่งชัน": {"lat": 13.7769, "lng": 100.4497},
    "บางกอกน้อย": {"lat": 13.7608, "lng": 100.4728},
    "บางขุนเทียน": {"lat": 13.6261, "lng": 100.4350},
    "ภาษีเจริญ": {"lat": 13.7144, "lng": 100.4336},
    "หนองแขม": {"lat": 13.7058, "lng": 100.3547},
    "ราษฎร์บูรณะ": {"lat": 13.6819, "lng": 100.5019},
    "บางพลัด": {"lat": 13.7928, "lng": 100.4972},
    "ดินแดง": {"lat": 13.7697, "lng": 100.5603},
    "บึงกุ่ม": {"lat": 13.7853, "lng": 100.6653},
    "สาทร": {"lat": 13.7214, "lng": 100.5261},
    "บางซื่อ": {"lat": 13.8097, "lng": 100.5303},
    "จตุจักร": {"lat": 13.8286, "lng": 100.5600},
    "บางคอแหลม": {"lat": 13.6933, "lng": 100.5025},
    "ประเวศ": {"lat": 13.7169, "lng": 100.6978},
    "คลองเตย": {"lat": 13.7081, "lng": 100.5844},
    "สวนหลวง": {"lat": 13.7306, "lng": 100.6447},
    "จอมทอง": {"lat": 13.6775, "lng": 100.4572},
    "ดอนเมือง": {"lat": 13.9133, "lng": 100.5919},
    "ราชเทวี": {"lat": 13.7589, "lng": 100.5347},
    "ลาดพร้าว": {"lat": 13.8036, "lng": 100.6056},
    "วัฒนา": {"lat": 13.7381, "lng": 100.5853},
    "บางแค": {"lat": 13.6922, "lng": 100.3956},
    "หลักสี่": {"lat": 13.8875, "lng": 100.5756},
    "สายไหม": {"lat": 13.9189, "lng": 100.6458},
    "คันนายาว": {"lat": 13.8267, "lng": 100.6861},
    "สะพานสูง": {"lat": 13.7700, "lng": 100.6828},
    "วังทองหลาง": {"lat": 13.7856, "lng": 100.6075},
    "คลองสามวา": {"lat": 13.8597, "lng": 100.7244},
    "บางนา": {"lat": 13.6681, "lng": 100.6053},
    "ทวีวัฒนา": {"lat": 13.7886, "lng": 100.3347},
    "ทุ่งครุ": {"lat": 13.6472, "lng": 100.5044},
    "บางบอน": {"lat": 13.6592, "lng": 100.3958}
}

PROVINCES_DICT = {
    "กรุงเทพมหานคร": {"lat": 13.7563, "lng": 100.5018, "districts": BANGKOK_DISTRICTS},
    "กระบี่": {"lat": 8.0863, "lng": 98.9063},
    "กาญจนบุรี": {"lat": 14.0228, "lng": 99.5328},
    "กาฬสินธุ์": {"lat": 16.4322, "lng": 103.5061},
    "กำแพงเพชร": {"lat": 16.4828, "lng": 99.5227},
    "ขอนแก่น": {"lat": 16.4419, "lng": 102.8359},
    "จันทบุรี": {"lat": 12.6114, "lng": 102.1039},
    "ฉะเชิงเทรา": {"lat": 13.6904, "lng": 101.0779},
    "ชลบุรี": {"lat": 13.3611, "lng": 100.9847},
    "ชัยนาท": {"lat": 15.1852, "lng": 100.1252},
    "ชัยภูมิ": {"lat": 15.8063, "lng": 102.0315},
    "ชุมพร": {"lat": 10.4930, "lng": 99.1800},
    "เชียงราย": {"lat": 19.9105, "lng": 99.8406},
    "เชียงใหม่": {"lat": 18.7883, "lng": 98.9853},
    "ตรัง": {"lat": 7.5563, "lng": 99.6114},
    "ตราด": {"lat": 12.2428, "lng": 102.5175},
    "ตาก": {"lat": 16.8839, "lng": 99.1258},
    "นครนายก": {"lat": 14.2069, "lng": 101.2131},
    "นครปฐม": {"lat": 13.8196, "lng": 100.0443},
    "นครพนม": {"lat": 17.3999, "lng": 104.7844},
    "นครราชสีมา": {"lat": 14.9799, "lng": 102.0978},
    "นครศรีธรรมราช": {"lat": 8.4304, "lng": 99.9631},
    "นครสวรรค์": {"lat": 15.6987, "lng": 100.1199},
    "นนทบุรี": {"lat": 13.8621, "lng": 100.5134},
    "นราธิวาส": {"lat": 6.4255, "lng": 101.8253},
    "น่าน": {"lat": 18.7831, "lng": 100.7782},
    "บึงกาฬ": {"lat": 18.3609, "lng": 103.6465},
    "บุรีรัมย์": {"lat": 14.9930, "lng": 103.1029},
    "ปทุมธานี": {"lat": 14.0208, "lng": 100.5250},
    "ประจวบคีรีขันธ์": {"lat": 11.8124, "lng": 99.7972},
    "ปราจีนบุรี": {"lat": 14.0509, "lng": 101.3734},
    "ปัตตานี": {"lat": 6.8696, "lng": 101.2501},
    "พระนครศรีอยุธยา": {"lat": 14.3532, "lng": 100.5684},
    "พะเยา": {"lat": 19.1664, "lng": 99.9022},
    "พังงา": {"lat": 8.4509, "lng": 98.5255},
    "พัทลุง": {"lat": 7.6167, "lng": 100.0740},
    "พิจิตร": {"lat": 16.4415, "lng": 100.3488},
    "พิษณุโลก": {"lat": 16.8211, "lng": 100.2659},
    "เพชรบุรี": {"lat": 13.1114, "lng": 99.9391},
    "เพชรบูรณ์": {"lat": 16.4190, "lng": 101.1567},
    "แพร่": {"lat": 18.1446, "lng": 100.1410},
    "ภูเก็ต": {"lat": 7.8804, "lng": 98.3923},
    "มหาสารคาม": {"lat": 16.1848, "lng": 103.3007},
    "มุกดาหาร": {"lat": 16.5436, "lng": 104.7235},
    "แม่ฮ่องสอน": {"lat": 19.3020, "lng": 97.9654},
    "ยโสธร": {"lat": 15.7926, "lng": 104.1453},
    "ยะลา": {"lat": 6.5411, "lng": 101.2813},
    "ร้อยเอ็ด": {"lat": 16.0538, "lng": 103.6520},
    "ระนอง": {"lat": 9.9658, "lng": 98.6348},
    "ระยอง": {"lat": 12.6814, "lng": 101.2816},
    "ราชบุรี": {"lat": 13.5283, "lng": 99.8134},
    "ลพบุรี": {"lat": 14.7995, "lng": 100.6534},
    "ลำปาง": {"lat": 18.2888, "lng": 99.4928},
    "ลำพูน": {"lat": 18.5744, "lng": 99.0087},
    "เลย": {"lat": 17.4860, "lng": 101.7223},
    "ศรีสะเกษ": {"lat": 15.1186, "lng": 104.3220},
    "สกลนคร": {"lat": 17.1546, "lng": 104.1486},
    "สงขลา": {"lat": 7.1898, "lng": 100.5954},
    "สตูล": {"lat": 6.6238, "lng": 100.0674},
    "สมุทรปราการ": {"lat": 13.5991, "lng": 100.5998},
    "สมุทรสงคราม": {"lat": 13.4098, "lng": 99.9968},
    "สมุทรสาคร": {"lat": 13.5475, "lng": 100.2744},
    "สระแก้ว": {"lat": 13.8140, "lng": 102.0726},
    "สระบุรี": {"lat": 14.5289, "lng": 100.9108},
    "สิงห์บุรี": {"lat": 14.8936, "lng": 100.4015},
    "สุโขทัย": {"lat": 17.0078, "lng": 99.8230},
    "สุพรรณบุรี": {"lat": 14.4745, "lng": 100.1177},
    "สุราษฎร์ธานี": {"lat": 9.1382, "lng": 99.3217},
    "สุรินทร์": {"lat": 14.8818, "lng": 103.4936},
    "หนองคาย": {"lat": 17.8783, "lng": 102.7420},
    "หนองบัวลำภู": {"lat": 17.2044, "lng": 102.4407},
    "อ่างทอง": {"lat": 14.5896, "lng": 100.4550},
    "อำนาจเจริญ": {"lat": 15.8585, "lng": 104.6258},
    "อุดรธานี": {"lat": 17.4157, "lng": 102.7859},
    "อุตรดิตถ์": {"lat": 17.6201, "lng": 100.0993},
    "อุทัยธานี": {"lat": 15.3835, "lng": 100.0245},
    "อุบลราชธานี": {"lat": 15.2448, "lng": 104.8473}
}

def solve_kepler(M_deg, e):
    M = normalize_degrees(M_deg) * DEG2RAD
    E = M
    for _ in range(15):
        delta = E - e * math.sin(E) - M
        if abs(delta) < 1e-7:
            break
        E -= delta / (1.0 - e * math.cos(E))
    return E

def get_planet_helio(a, e, I, L, w, node):
    M_deg = L - w
    E = solve_kepler(M_deg, e)
    x_prime = a * (math.cos(E) - e)
    y_prime = a * math.sqrt(1.0 - e * e) * math.sin(E)
    w_rad = (w - node) * DEG2RAD
    node_rad = node * DEG2RAD
    inc_rad = I * DEG2RAD

    x = (cos_d(node) * math.cos(w_rad) - sin_d(node) * math.sin(w_rad) * math.cos(inc_rad)) * x_prime \
      + (-cos_d(node) * math.sin(w_rad) - sin_d(node) * math.cos(w_rad) * math.cos(inc_rad)) * y_prime
    y = (sin_d(node) * math.cos(w_rad) + cos_d(node) * math.sin(w_rad) * math.cos(inc_rad)) * x_prime \
      + (-sin_d(node) * math.sin(w_rad) + cos_d(node) * math.cos(w_rad) * math.cos(inc_rad)) * y_prime
    z = (math.sin(w_rad) * math.sin(inc_rad)) * x_prime + (math.cos(w_rad) * math.sin(inc_rad)) * y_prime
    return x, y, z

def get_earth_helio(T):
    return get_planet_helio(1.00000261 + 0.00000562 * T, 0.01671123 - 0.00004392 * T, -0.00001531, 100.46457166 + 35999.37244981 * T, 102.93768193 + 0.32327364 * T, 0.0)

def get_geocentric_long(pH, eH):
    dx = pH[0] - eH[0]
    dy = pH[1] - eH[1]
    return normalize_degrees(math.atan2(dy, dx) * RAD2DEG)

def calculate_planets(jd):
    T = (jd - 2451545.0) / 36525.0
    ayanamsa = get_lahiri_ayanamsa(jd)
    eH = get_earth_helio(T)

    # Sun
    L0 = normalize_degrees(280.46646 + 36000.76983 * T)
    M = normalize_degrees(357.52911 + 35999.05029 * T)
    C = (1.914602 - 0.004817 * T) * sin_d(M) + 0.019993 * sin_d(2 * M)
    sun_trop = normalize_degrees(L0 + C)

    # Moon
    L_prime = normalize_degrees(218.3164477 + 481267.88123421 * T)
    D = normalize_degrees(297.8501921 + 445267.1114034 * T)
    M_prime = normalize_degrees(134.9633964 + 477198.8675055 * T)
    sumL = 6.288774 * sin_d(M_prime) + 1.274027 * sin_d(2 * D - M_prime) + 0.658314 * sin_d(2 * D)
    moon_trop = normalize_degrees(L_prime + sumL)

    # Planets
    merc_trop = get_geocentric_long(get_planet_helio(0.38709843, 0.20563661, 7.00559432, 252.25166724 + 149472.67486623 * T, 77.45771895, 48.33961819), eH)
    ven_trop = get_geocentric_long(get_planet_helio(0.72332102, 0.00676399, 3.39777545, 181.97970850 + 58517.81560260 * T, 131.76755713, 76.67261496), eH)
    mars_trop = get_geocentric_long(get_planet_helio(1.52371243, 0.09336511, 1.85181869, -4.56813164 + 19140.29934243 * T, -23.99172202, 49.71320984), eH)
    jup_trop = get_geocentric_long(get_planet_helio(5.20248019, 0.04853590, 1.29861416, 34.33479152 + 3034.90371757 * T, 14.27495244, 100.29282654), eH)
    sat_trop = get_geocentric_long(get_planet_helio(9.54149883, 0.05550825, 2.49424102, 50.07571329 + 1222.11494724 * T, 92.86136063, 113.63998702), eH)
    uranus_trop = get_geocentric_long(get_planet_helio(19.18916464, 0.04685740, 0.77298127, 314.20272064 + 428.49512595 * T, 172.43281431, 73.96250215), eH)
    rahu_trop = normalize_degrees(125.0445550 - 1934.1361849 * T)
    ketu_trop = normalize_degrees(rahu_trop + 180.0)

    trop_map = {
        1: sun_trop, 2: moon_trop, 3: mars_trop, 4: merc_trop, 5: jup_trop,
        6: ven_trop, 7: sat_trop, 8: rahu_trop, 9: ketu_trop, 0: uranus_trop
    }

    result = []
    for pid in [1, 2, 3, 4, 5, 6, 7, 8, 9, 0]:
        sid_deg = normalize_degrees(trop_map[pid] - ayanamsa)
        detail = degree_to_sign_detail(sid_deg)
        meta = PLANETS_META[pid]
        sign_info = ZODIAC_SIGNS[detail["signId"]]
        result.append({
            "id": pid,
            "symbol": meta["symbol"],
            "name": meta["name"],
            "keyword": meta["keyword"],
            "degree": sid_deg,
            "signId": detail["signId"],
            "signName": sign_info["thaiName"],
            "signDegree": detail["signDegree"],
            "arcMinutes": detail["arcMinutes"]
        })
    return result

# 1. การคำนวณลัคนาแบบอันโตนาทีสามัญ (สุริยยาตร์ สมผุสอาทิตย์อุทัย + ตัดเวลาท้องถิ่น LMT) -> มาตรฐานโหราศาสตร์ไทย
def calculate_ascendant_antona(year, month, day, hour, minute, lng, tz_offset=7.0):
    # LMT offset from local standard meridian (15 deg per UTC hour; Thailand = 105E, 1 deg = 4 minutes)
    std_meridian = float(tz_offset) * 15.0
    lmt_offset = (std_meridian - lng) * 4.0
    total_min = hour * 60.0 + minute - lmt_offset
    while total_min < 0:
        total_min += 1440.0
    total_min = total_min % 1440.0

    # Sun position at sunrise (06:00 local standard time -> UTC)
    sun_dt_utc = datetime.datetime(year, month, day, 6, 0) - datetime.timedelta(hours=float(tz_offset))
    jd_sun = date_to_julian_day(
        sun_dt_utc.year, sun_dt_utc.month, sun_dt_utc.day,
        sun_dt_utc.hour, sun_dt_utc.minute
    )
    planets = calculate_planets(jd_sun)
    sun = next(p for p in planets if p['id'] == 1)

    sun_sign = sun['signId']
    sun_deg = sun['signDegree'] + sun['arcMinutes'] / 60.0

    elapsed = (total_min - 360.0) % 1440.0
    time_rem_sun = ((30.0 - sun_deg) / 30.0) * ANTONA_TI_SAMANYA[sun_sign]

    if elapsed < time_rem_sun:
        asc_sign = sun_sign
        asc_deg = sun_deg + (elapsed / ANTONA_TI_SAMANYA[sun_sign]) * 30.0
    else:
        elapsed -= time_rem_sun
        curr_sign = (sun_sign + 1) % 12
        while elapsed >= ANTONA_TI_SAMANYA[curr_sign]:
            elapsed -= ANTONA_TI_SAMANYA[curr_sign]
            curr_sign = (curr_sign + 1) % 12
        asc_sign = curr_sign
        asc_deg = (elapsed / ANTONA_TI_SAMANYA[curr_sign]) * 30.0

    sign_info = ZODIAC_SIGNS[asc_sign]
    sign_deg_int = int(asc_deg)
    arc_min_int = int((asc_deg - sign_deg_int) * 60.0)

    nakshatras = [
        "อัศวินี (ทลิทโทฤกษ์)", "ภรณี (มหัทธโนฤกษ์)", "กฤติกา (โจโรฤกษ์)", "โรหิณี (ภูมิปาโลฤกษ์)",
        "มฤคศิระ (เทศาตรีฤกษ์)", "อารทรา (เทวีฤกษ์)", "ปุนัพสุ (เพชฌฆาตฤกษ์)", "ปุษยะ (ราชาฤกษ์)", "อาศเลษา (สมโณฤกษ์)"
    ]
    nak_idx = int((asc_sign * 30 + asc_deg) // (360.0 / 27.0)) % len(nakshatras)

    return {
        "degree": asc_sign * 30.0 + asc_deg,
        "signId": asc_sign,
        "signName": sign_info["thaiName"],
        "signDegree": sign_deg_int,
        "arcMinutes": arc_min_int,
        "nakshatra": nakshatras[nak_idx],
        "method": "สุริยยาตร์ (อันโตนาทีสามัญ สมผุสอาทิตย์อุทัย)",
        "lmtOffset": lmt_offset,
        "lmtTime": f"{int(total_min // 60):02d}:{int(total_min % 60):02d}"
    }

# 2. การคำนวณลัคนาแบบนิรายนะวิธี ลาหิรี (Local Sidereal Time / RAMC)
def calculate_ascendant_nirayana(jd, lat, lng):
    T = (jd - 2451545.0) / 36525.0
    gmst = normalize_degrees(280.46061837 + 360.98564736629 * (jd - 2451545.0))
    lmst = normalize_degrees(gmst + lng)
    eps = (23.4392911 - 0.0130042 * T) * DEG2RAD
    phi = lat * DEG2RAD
    ramc = lmst * DEG2RAD

    y = math.cos(ramc)
    x = -math.sin(ramc) * math.cos(eps) - math.tan(phi) * math.sin(eps)
    asc_trop = normalize_degrees(math.atan2(y, x) * RAD2DEG)
    ayanamsa = get_lahiri_ayanamsa(jd)
    asc_sid = normalize_degrees(asc_trop - ayanamsa)
    detail = degree_to_sign_detail(asc_sid)
    sign_info = ZODIAC_SIGNS[detail["signId"]]

    nakshatras = [
        "อัศวินี (ทลิทโทฤกษ์)", "ภรณี (มหัทธโนฤกษ์)", "กฤติกา (โจโรฤกษ์)", "โรหิณี (ภูมิปาโลฤกษ์)",
        "มฤคศิระ (เทศาตรีฤกษ์)", "อารทรา (เทวีฤกษ์)", "ปุนัพสุ (เพชฌฆาตฤกษ์)", "ปุษยะ (ราชาฤกษ์)", "อาศเลษา (สมโณฤกษ์)"
    ]
    nak_idx = int(asc_sid // (360.0 / 27.0)) % len(nakshatras)

    return {
        "degree": asc_sid,
        "signId": detail["signId"],
        "signName": sign_info["thaiName"],
        "signDegree": detail["signDegree"],
        "arcMinutes": detail["arcMinutes"],
        "nakshatra": nakshatras[nak_idx],
        "method": "นิรายนะวิธี (ลาหิรี Ayanamsa / เวลานักษัตร RAMC)"
    }

def resolve_coordinates(prov_name, district_name=""):
    if prov_name in PROVINCES_DICT:
        prov_data = PROVINCES_DICT[prov_name]
        districts = prov_data.get("districts", {})
        if district_name and district_name in districts:
            d_coords = districts[district_name]
            coords = {"lat": d_coords["lat"], "lng": d_coords["lng"], "tz": 7.0, "is_abroad": False}
        else:
            coords = {"lat": prov_data["lat"], "lng": prov_data["lng"], "tz": 7.0, "is_abroad": False}
        return coords, prov_data

    country = resolve_country(prov_name)
    if country:
        coords = {
            "lat": country["lat"],
            "lng": country["lng"],
            "tz": float(country.get("tz", 0.0)),
            "is_abroad": True,
            "country": country
        }
        return coords, country

    prov_data = PROVINCES_DICT["กรุงเทพมหานคร"]
    coords = {"lat": prov_data["lat"], "lng": prov_data["lng"], "tz": 7.0, "is_abroad": False}
    return coords, prov_data

def calculate_local_solar_times(year, month, day, lat, lng, tz_offset=7.0):
    """
    Calculates precise local sunrise, sunset, and solar noon in local standard time
    (defaults to Thai Standard Time UTC+7 / 105°E meridian).
    """
    dt = datetime.date(year, month, day)
    day_of_year = dt.timetuple().tm_yday
    gamma = 2.0 * math.pi / 365.0 * (day_of_year - 1)
    eqtime = 229.18 * (0.000075 + 0.001868 * math.cos(gamma) - 0.032077 * math.sin(gamma) - 0.014615 * math.cos(2 * gamma) - 0.040849 * math.sin(2 * gamma))
    decl = 0.006918 - 0.399912 * math.cos(gamma) + 0.070257 * math.sin(gamma) - 0.006758 * math.cos(2 * gamma) + 0.000907 * math.sin(2 * gamma)
    
    lat_rad = math.radians(lat)
    zenith = math.radians(90.8333) # Official sunrise zenith
    cos_ha = math.cos(zenith) / (math.cos(lat_rad) * math.cos(decl)) - math.tan(lat_rad) * math.tan(decl)
    cos_ha = max(-1.0, min(1.0, cos_ha))
    ha_deg = math.degrees(math.acos(cos_ha))
    
    std_meridian = float(tz_offset) * 15.0
    solar_noon_min = 720.0 + 4.0 * (std_meridian - lng) - eqtime
    sunrise_min = solar_noon_min - ha_deg * 4.0
    sunset_min = solar_noon_min + ha_deg * 4.0
    
    def min_to_str(m):
        m = (m + 1440.0) % 1440.0
        hh = int(m // 60)
        mm = int(round(m % 60))
        if mm == 60:
            hh = (hh + 1) % 24
            mm = 0
        return f"{hh:02d}:{mm:02d}"
        
    return {
        "sunriseMinutes": sunrise_min,
        "sunsetMinutes": sunset_min,
        "solarNoonMinutes": solar_noon_min,
        "sunriseStr": min_to_str(sunrise_min),
        "sunsetStr": min_to_str(sunset_min),
        "solarNoonStr": min_to_str(solar_noon_min),
        "minToStr": min_to_str
    }

def calculate_transit_horizon(ty, tm, td, transit_coords, natal_asc_sign):
    """
    Calculates rising sign at local transit location and its astrological relationship with natal ascendant.
    """
    tz_offset = float(transit_coords.get("tz", 7.0))
    transit_asc = calculate_ascendant_antona(ty, tm, td, 6, 0, transit_coords["lng"], tz_offset=tz_offset)
    diff = (transit_asc["signId"] - natal_asc_sign + 12) % 12
    house_relation = BHAVAS_LIST[diff]
    
    aspect_notes = {
        0: "กุมลัคน์เดิม (ตนุ) — พลังแห่งตัวตนเข้มข้น มีความมั่นใจและริเริ่มสิ่งใหม่ได้ดีเยี่ยม",
        1: "กดุมภะ (ภพ 2) — ส่องผลต่อเรื่องการเงิน ทรัพย์สิน และการหารายได้เป็นหลัก",
        2: "สหัชชะ (ภพ 3) โยคหน้า — มิตรสหายและการติดต่อสื่อสารเกื้อหนุน การเดินทางราบรื่น",
        3: "พันธุ (ภพ 4) จตุโกณ — เน้นเรื่องหลักทรัพย์ บ้าน ครอบครัว และความมั่นคง",
        4: "ปุตตะ (ภพ 5) ตรีโกณธาตุ — จุดประกายความคิดสร้างสรรค์ เสี่ยงโชค และความรักสดชื่น",
        5: "อริ (ภพ 6) — ควรระวังเรื่องข้อขัดแย้ง บริวาร หรือการจัดการหนี้สิน",
        6: "ปัตนิ (ภพ 7) เล็งลัคน์ — เน้นปฏิสัมพันธ์กับหุ้นส่วน คู่สัญญา หรือคนรักอย่างใกล้ชิด",
        7: "มรณะ (ภพ 8) — เหมาะกับการเคลียร์งานเก่า การศึกษาค้นคว้า และปรับปรุงสิ่งเดิม",
        8: "ศุภะ (ภพ 9) ตรีโกณธาตุ — ผู้ใหญ่เมตตา มีโชคดีเรื่องการเรียน การทำงาน และความสำเร็จ",
        9: "กัมมะ (ภพ 10) จตุโกณ — หน้าที่การงานเด่นชัด ผลงานเป็นที่ประจักษ์ มีภาระหน้าที่สำคัญ",
        10: "ลาภะ (ภพ 11) โยคหลัง — ได้รับผลประโยชน์ โชคลาภ และความสำเร็จเกินคาดหมาย",
        11: "วินาศ (ภพ 12) — เหมาะแก่การทำงานเบื้องหลัง การวางแผนลับ และการทำสมาธิบำเพ็ญบุญ"
    }
    
    return {
        "signId": transit_asc["signId"],
        "signName": transit_asc["signName"],
        "signDegree": transit_asc["signDegree"],
        "arcMinutes": transit_asc["arcMinutes"],
        "houseName": house_relation["name"],
        "relationshipNote": aspect_notes.get(diff, "เกื้อหนุนดวงชะตา")
    }

def _parse_birth_date(date_val):
    if not date_val or not isinstance(date_val, str):
        return 1995, 8, 12
    s = date_val.strip()
    if s.lower() in ("none", "undefined", "null", ""):
        return 1995, 8, 12
    parts = s.split("-")
    if len(parts) != 3:
        return 1995, 8, 12
    try:
        y, m, d = int(parts[0]), int(parts[1]), int(parts[2])
        if y > 2400:
            y -= 543
        if not (1 <= m <= 12 and 1 <= d <= 31 and 1800 <= y <= 2650):
            return 1995, 8, 12
        return y, m, d
    except Exception:
        return 1995, 8, 12

def _parse_birth_time(time_val):
    if not time_val or not isinstance(time_val, str):
        return 8, 30
    s = time_val.strip()
    if s.lower() in ("none", "undefined", "null", ""):
        return 8, 30
    parts = s.split(":")
    if len(parts) < 2:
        return 8, 30
    try:
        h, m = int(parts[0]), int(parts[1])
        if not (0 <= h <= 23 and 0 <= m <= 59):
            return 8, 30
        return h, m
    except Exception:
        return 8, 30

def _parse_target_date(target_val):
    now_th = datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=7)
    if not target_val or not isinstance(target_val, str):
        return now_th.year, now_th.month, now_th.day, now_th.strftime("%Y-%m-%d")
    s = target_val.strip()
    if s.lower() in ("none", "undefined", "null", ""):
        return now_th.year, now_th.month, now_th.day, now_th.strftime("%Y-%m-%d")
    parts = s.split("-")
    if len(parts) != 3:
        return now_th.year, now_th.month, now_th.day, now_th.strftime("%Y-%m-%d")
    try:
        y, m, d = int(parts[0]), int(parts[1]), int(parts[2])
        if y > 2400:
            y -= 543
        if not (1 <= m <= 12 and 1 <= d <= 31):
            return now_th.year, now_th.month, now_th.day, now_th.strftime("%Y-%m-%d")
        return y, m, d, f"{y:04d}-{m:02d}-{d:02d}"
    except Exception:
        return now_th.year, now_th.month, now_th.day, now_th.strftime("%Y-%m-%d")

def get_horoscope(birth_dict, target_date_str=""):
    ty, tm, td, target_date_str = _parse_target_date(target_date_str)

    # Parse birth info safely (supports camelCase and snake_case)
    b_date_raw = birth_dict.get("birthDate") or birth_dict.get("birth_date")
    b_time_raw = birth_dict.get("birthTime") or birth_dict.get("birth_time")
    by, bm, bd = _parse_birth_date(b_date_raw)
    bh, bmin = _parse_birth_time(b_time_raw)
    prov_name = birth_dict.get("province") or birth_dict.get("birth_province") or "กรุงเทพมหานคร"
    if str(prov_name).lower() in ("none", "undefined", "null", ""):
        prov_name = "กรุงเทพมหานคร"
    district_name = birth_dict.get("district") or birth_dict.get("birth_district") or "พระนคร"
    if str(district_name).lower() in ("none", "undefined", "null", ""):
        district_name = "พระนคร"
    calc_method = birth_dict.get("calcMethod") or birth_dict.get("calc_method") or "suriyayatra" # default suriyayatra
    if str(calc_method).lower() in ("none", "undefined", "null", ""):
        calc_method = "suriyayatra"

    # Resolve birth coordinates
    coords, prov_data = resolve_coordinates(prov_name, district_name)
    birth_lmt_offset = (105.0 - coords["lng"]) * 4.0

    # UTC+7 to UTC for planets calculation
    birth_dt = datetime.datetime(by, bm, bd, bh, bmin) - datetime.timedelta(hours=7)
    jd_birth = date_to_julian_day(birth_dt.year, birth_dt.month, birth_dt.day, birth_dt.hour, birth_dt.minute)

    # Natal planets
    natal_planets = calculate_planets(jd_birth)

    # Calculate Ascendant based on chosen method
    if calc_method == "suriyayatra":
        ascendant = calculate_ascendant_antona(by, bm, bd, bh, bmin, coords["lng"])
    else:
        ascendant = calculate_ascendant_nirayana(jd_birth, coords["lat"], coords["lng"])

    asc_sign = ascendant["signId"]

    # Natal houses
    natal_houses = []
    for h in BHAVAS_LIST:
        hid = h["id"]
        sign_id = (asc_sign + hid - 1) % 12
        planets_in_h = [p for p in natal_planets if p["signId"] == sign_id]
        for p in planets_in_h:
            p["houseId"] = hid
            p["houseName"] = h["name"]
        natal_houses.append({
            "id": hid,
            "name": h["name"],
            "signId": sign_id,
            "signName": ZODIAC_SIGNS[sign_id]["thaiName"],
            "meaning": h["meaning"]
        })

    # Transit chart
    transit_dt = datetime.datetime(ty, tm, td, 6, 0) - datetime.timedelta(hours=7)
    jd_transit = date_to_julian_day(transit_dt.year, transit_dt.month, transit_dt.day, transit_dt.hour, transit_dt.minute)
    transit_planets = calculate_planets(jd_transit)

    # Map transit planets to natal houses
    transit_by_house = {i: [] for i in range(1, 13)}
    for tp in transit_planets:
        diff = (tp["signId"] - asc_sign + 12) % 12
        hid = diff + 1
        tp["houseId"] = hid
        tp["houseName"] = BHAVAS_LIST[hid - 1]["name"]
        transit_by_house[hid].append(tp)

    moon_tp = next(p for p in transit_planets if p["id"] == 2)
    moon_house_id = moon_tp.get("houseId", 1)
    moon_house_name = moon_tp.get("houseName", "ตนุ")

    # Transit location resolution & solar times (supports both 77 Thai provinces and worldwide countries)
    is_same_location = birth_dict.get("isSameLocation", True)
    if isinstance(is_same_location, str):
        is_same_location = is_same_location.lower() in ("true", "1", "yes")

    transit_is_abroad_flag = birth_dict.get("transitIsAbroad", birth_dict.get("transit_is_abroad", False))
    if isinstance(transit_is_abroad_flag, str):
        transit_is_abroad_flag = transit_is_abroad_flag.lower() in ("true", "1", "yes")

    explicit_country = birth_dict.get("transitCountry") or birth_dict.get("transit_country") or ""
    if transit_is_abroad_flag and explicit_country:
        is_same_location = False
        transit_prov_name = explicit_country
        transit_district_name = ""
    elif is_same_location:
        transit_prov_name = prov_name
        transit_district_name = district_name
    else:
        transit_prov_name = birth_dict.get("transitProvince") or birth_dict.get("transit_province") or prov_name
        transit_district_name = birth_dict.get("transitDistrict") or birth_dict.get("transit_district") or ""

    transit_coords, _ = resolve_coordinates(transit_prov_name, transit_district_name)
    transit_is_abroad = bool(transit_coords.get("is_abroad", False))
    transit_tz = float(transit_coords.get("tz", 7.0))
    transit_tz_label = format_tz_label(transit_tz)
    transit_country_info = transit_coords.get("country") or {}
    if transit_is_abroad and transit_country_info:
        is_same_location = False
        transit_prov_name = transit_country_info["th"]
        if not transit_district_name or transit_district_name.startswith("อำเภอเมือง"):
            transit_district_name = f"{transit_country_info['capital']} ({transit_country_info['en']})"

    transit_lmt_offset = (transit_tz * 15.0 - transit_coords["lng"]) * 4.0

    # Local solar times (sunrise, sunset, solar noon) at transit location (local standard time)
    solar_times = calculate_local_solar_times(ty, tm, td, transit_coords["lat"], transit_coords["lng"], tz_offset=transit_tz)
    
    # Calculate Transit Horizon (Rising sign at transit location and aspect to natal ascendant)
    transit_horizon = calculate_transit_horizon(ty, tm, td, transit_coords, asc_sign)
    weekday_idx = datetime.datetime(ty, tm, td).weekday() # 0=Mon, 6=Sun

    # Synthesize rich, detailed daily forecasts across all categories
    categories = synthesize_detailed_categories(
        asc_sign, ascendant["signName"], moon_house_id, moon_house_name,
        transit_by_house, transit_horizon, weekday_idx, ty, tm, td
    )

    # Synthesize detailed lucky boosters, thaksa, chants & auspicious windows
    lucky_info = synthesize_detailed_lucky(
        weekday_idx, ty, tm, td, solar_times, transit_prov_name,
        asc_sign=asc_sign,
        birth_dict=birth_dict,
        transit_by_house=transit_by_house,
        transit_planets=transit_planets,
        natal_planets=natal_planets
    )

    # Add transit location specific highlight to overall category
    if transit_is_abroad and transit_country_info:
        categories["overall"]["highlights"].append(
            f"สถานที่จร (ต่างประเทศ): {transit_country_info.get('flag', '🌍')} {transit_prov_name} ({transit_district_name}) อาทิตย์อุทัย {solar_times['sunriseStr']} น. เวลาท้องถิ่น ({transit_tz_label})"
        )
    elif not is_same_location:
        categories["overall"]["highlights"].append(
            f"สถานที่จร (ปัจจุบัน): {transit_prov_name} ({transit_district_name or 'อำเภอเมือง'}) อาทิตย์อุทัย {solar_times['sunriseStr']} น. (LMT ปัจจุบัน: ตัด {transit_lmt_offset:.1f} นาที)"
        )
    else:
        categories["overall"]["highlights"].append(
            f"สถานที่จร: สถิต ณ ภูมิลำเนาเกิด (อาทิตย์อุทัย {solar_times['sunriseStr']} น. / อัสดง {solar_times['sunsetStr']} น.)"
        )

    final_transit_district = (
        transit_district_name
        if transit_district_name
        else ("พระนคร" if transit_prov_name == "กรุงเทพมหานคร" else f"อำเภอเมือง{transit_prov_name}")
    )

    return {
        "date": target_date_str,
        "natalChart": {
            "birthInfo": {
                **birth_dict,
                "district": district_name,
                "calcMethod": calc_method,
                "latitude": coords["lat"],
                "longitude": coords["lng"],
                "lmtOffset": round(birth_lmt_offset, 2)
            },
            "ascendant": ascendant,
            "planets": natal_planets,
            "houses": natal_houses,
            "ayanamsa": get_lahiri_ayanamsa(jd_birth)
        },
        "transitLocation": {
            "isSameLocation": is_same_location,
            "isAbroad": transit_is_abroad,
            "province": transit_prov_name,
            "district": final_transit_district,
            "countryEn": transit_country_info.get("en", ""),
            "countryFlag": transit_country_info.get("flag", ""),
            "tzOffset": transit_tz,
            "tzLabel": transit_tz_label,
            "latitude": transit_coords["lat"],
            "longitude": transit_coords["lng"],
            "lmtOffsetMinutes": round(transit_lmt_offset, 2),
            "sunriseTime": solar_times["sunriseStr"],
            "sunsetTime": solar_times["sunsetStr"],
            "solarNoonTime": solar_times["solarNoonStr"],
            "transitHorizon": transit_horizon
        },
        "transitChart": {
            "targetDate": target_date_str,
            "planets": transit_planets
        },
        "categories": categories,
        "luckyInfo": lucky_info,
        "quickSummary": f"ดวงรายวันลัคนาราศี{ascendant['signName']}: {categories['overall']['theme']} (คะแนนรวม {categories['overall']['score']}%)"
    }

def compute_28day_forecast(birth_dict: dict, start_date_str: str = None) -> dict:
    """
    Compute a 28-day forward astrological forecast trend from start_date_str.
    Identifies:
      - Daily score trend for 28 days
      - Top Golden Auspicious Days (วันมงคลทำการใหญ่ เช่น เซ็นสัญญา ออกรถ เปิดตัว ลงทุน)
      - Top Caution Days (วันควรระวัง ชะลอเรื่องสำคัญ มีสติรอบคอบ)
      - 4-week phase breakdown (Weeks 1 to 4)
    """
    now_th = datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=7)
    if start_date_str:
        try:
            start_dt = datetime.datetime.strptime(start_date_str, "%Y-%m-%d").date()
        except ValueError:
            start_dt = now_th.date()
    else:
        start_dt = now_th.date()

    thai_days = ["จันทร์", "อังคาร", "พุธ", "พฤหัสบดี", "ศุกร์", "เสาร์", "อาทิตย์"]
    thai_months = ["", "ม.ค.", "ก.พ.", "มี.ค.", "เม.ย.", "พ.ค.", "มิ.ย.", "ก.ค.", "ส.ค.", "ก.ย.", "ต.ค.", "พ.ย.", "ธ.ค."]
    thai_full_months = ["", "มกราคม", "กุมภาพันธ์", "มีนาคม", "เมษายน", "พฤษภาคม", "มิถุนายน", "กรกฎาคม", "สิงหาคม", "กันยายน", "ตุลาคม", "พฤศจิกายน", "ธันวาคม"]

    days = []
    asc_name = ""
    for offset in range(28):
        cur_date = start_dt + datetime.timedelta(days=offset)
        d_str = cur_date.strftime("%Y-%m-%d")
        
        try:
            h = get_horoscope(birth_dict, d_str)
            cats = h.get("categories", {})
            ov = cats.get("overall", {})
            score = ov.get("score", 75)
            theme = ov.get("theme", "")
            career_sc = cats.get("career", {}).get("score", score)
            finance_sc = cats.get("finance", {}).get("score", score)
            love_sc = cats.get("love", {}).get("score", score)
            health_sc = cats.get("health", {}).get("score", score)
            if not asc_name:
                asc_name = h.get("natalChart", {}).get("ascendant", {}).get("signName", "")
        except Exception:
            score = 75
            theme = "ดวงชะตาราบรื่นปานกลาง"
            career_sc = finance_sc = love_sc = health_sc = 75

        day_name = thai_days[cur_date.weekday()]
        short_label = f"{day_name[:2]} {cur_date.day} {thai_months[cur_date.month]}"
        full_label = f"วัน{day_name}ที่ {cur_date.day} {thai_full_months[cur_date.month]}"

        cat_scores = [("การงาน", career_sc), ("การเงิน", finance_sc), ("ความรัก", love_sc), ("สุขภาพ", health_sc)]
        top_cat_name, top_cat_sc = max(cat_scores, key=lambda x: x[1])

        days.append({
            "offset": offset,
            "dayIndex": offset + 1,
            "date": d_str,
            "day": cur_date.day,
            "month": cur_date.month,
            "weekday": day_name,
            "shortLabel": short_label,
            "fullLabel": full_label,
            "score": score,
            "theme": theme,
            "topCategory": top_cat_name,
            "isToday": (offset == 0),
            "scores": {
                "overall": score,
                "career": career_sc,
                "finance": finance_sc,
                "love": love_sc,
                "health": health_sc
            }
        })

    sorted_days = sorted(days, key=lambda x: x["score"], reverse=True)
    highest_score = sorted_days[0]["score"]
    lowest_score = sorted_days[-1]["score"]
    avg_score = round(sum(d["score"] for d in days) / 28)

    golden_action_templates = [
        "เหมาะเซ็นสัญญา เจรจาธุรกิจ ปิดการขายสำคัญ",
        "เหมาะออกรถใหม่ ขึ้นบ้านใหม่ หรือเริ่มต้นโปรเจกต์ใหญ่",
        "เหมาะเจรจาขอความช่วยเหลือ ผู้ใหญ่อุปถัมภ์ สมัครงาน",
        "เหมาะลงทุน เสี่ยงโชคลาภ เจรจาเรื่องการเงิน"
    ]
    caution_templates = [
        "ควรระวังเอกสารสัญญาผิดพลาด ชะลอการตัดสินใจเรื่องใหญ่",
        "ระวังความใจร้อน ปากไว หลีกเลี่ยงข้อพิพาทและการปะทะ",
        "มีสติในการขับขี่เดินทาง และระวังค่าใช้จ่ายฉุกเฉิน",
        "งดเริ่มงานใหญ่ รักษาสุขภาพ และพักผ่อนให้เพียงพอ"
    ]

    golden_candidates = [d for d in sorted_days if d["score"] >= 80]
    if len(golden_candidates) < 3:
        golden_candidates = sorted_days[:3]
    golden_days = golden_candidates[:4]
    for idx, g in enumerate(golden_days):
        g["status"] = "golden"
        g["badge"] = "🌟 วันมงคลทำการใหญ่"
        g["actionAdvice"] = golden_action_templates[idx % len(golden_action_templates)]

    caution_candidates = [d for d in sorted_days[::-1] if d["score"] <= 68]
    if len(caution_candidates) < 2:
        caution_candidates = sorted_days[::-1][:2]
    caution_days = caution_candidates[:3]
    for idx, c in enumerate(caution_days):
        c["status"] = "caution"
        c["badge"] = "⚠️ วันควรระวังรอบคอบ"
        c["actionAdvice"] = caution_templates[idx % len(caution_templates)]

    golden_dates = {g["date"] for g in golden_days}
    caution_dates = {c["date"] for c in caution_days}
    for d in days:
        if d["date"] in golden_dates:
            d["status"] = "golden"
            d["badge"] = "🌟 วันมงคลทำการใหญ่"
        elif d["date"] in caution_dates:
            d["status"] = "caution"
            d["badge"] = "⚠️ วันควรระวังรอบคอบ"
        else:
            d["status"] = "steady"
            d["badge"] = "✨ ราบรื่นตามปกติ"
            d["actionAdvice"] = "ดำเนินงานตามแผน รักษาสมดุลชีวิตได้ดีเยี่ยม"

    weeks = []
    for w_idx in range(4):
        w_days = days[w_idx * 7 : (w_idx + 1) * 7]
        w_avg = round(sum(d["score"] for d in w_days) / 7)
        w_start = w_days[0]["shortLabel"]
        w_end = w_days[-1]["shortLabel"]
        
        if w_avg >= 80:
            w_theme = "สัปดาห์ทองแห่งความสำเร็จและโอกาสใหม่"
        elif w_avg >= 74:
            w_theme = "สัปดาห์แห่งความก้าวหน้าราบรื่นต่อเนื่อง"
        else:
            w_theme = "สัปดาห์เน้นความสุขุมรอบคอบและตั้งรับ"

        weeks.append({
            "weekNumber": w_idx + 1,
            "label": f"สัปดาห์ที่ {w_idx + 1} ({w_start} - {w_end})",
            "avgScore": w_avg,
            "theme": w_theme,
            "days": w_days
        })

    end_dt = start_dt + datetime.timedelta(days=27)
    date_range_label = f"{start_dt.day} {thai_months[start_dt.month]} - {end_dt.day} {thai_months[end_dt.month]} {start_dt.year + 543}"

    return {
        "startDate": start_dt.strftime("%Y-%m-%d"),
        "endDate": end_dt.strftime("%Y-%m-%d"),
        "dateRangeLabel": date_range_label,
        "ascendant": asc_name,
        "averageScore": avg_score,
        "highestScore": highest_score,
        "lowestScore": lowest_score,
        "peakDay": golden_days[0],
        "lowestDay": caution_days[0],
        "goldenDays": golden_days,
        "cautionDays": caution_days,
        "weeks": weeks,
        "days": days
    }

def compute_synastry(person1_dict: dict, person2_dict: dict, relationship_type: str = "love") -> dict:
    """
    Compute classical Thai astrology Synastry (ดวงสมพงษ์) between two birth charts.
    Analyzes:
      - Ascendant (Lagna) aspect & Zodiac Element compatibility (ธาตุเกื้อหนุน)
      - Moon signs (จิตใจและอารมณ์ความรู้สึก)
      - Venus & Mars / Jupiter friendship (ความเสน่หาและความเมตตาอุปถัมภ์)
      - 4 Dimensions: Love/Harmony, Wealth, Career, Family/Long-term
      - Concrete relationship strengths, mindful tips, lucky couple colors, and merit advice.
    """
    chart1 = get_horoscope(person1_dict)
    chart2 = get_horoscope(person2_dict)

    asc1 = chart1.get("natalChart", {}).get("ascendant", {})
    asc2 = chart2.get("natalChart", {}).get("ascendant", {})
    sign1_id = asc1.get("signId", 0)
    sign2_id = asc2.get("signId", 0)
    name1 = (person1_dict.get("name") or "คุณ").strip()
    name2 = (person2_dict.get("name") or "คนรัก").strip()

    ELEMENT_MAP = {
        0: ("ไฟ", "♈ เมษ"), 1: ("ดิน", "♉ พฤษภ"), 2: ("ลม", "♊ เมถุน"),
        3: ("น้ำ", "♋ กรกฎ"), 4: ("ไฟ", "♌ สิงห์"), 5: ("ดิน", "♍ กันย์"),
        6: ("ลม", "♎ ตุลย์"), 7: ("น้ำ", "♏ พิจิก"), 8: ("ไฟ", "♐ ธนู"),
        9: ("ดิน", "♑ มังกร"), 10: ("ลม", "♒ กุมภ์"), 11: ("น้ำ", "♓ มีน")
    }
    elem1, sign1_name = ELEMENT_MAP[sign1_id]
    elem2, sign2_name = ELEMENT_MAP[sign2_id]

    planets1 = {p["id"]: p for p in chart1.get("natalChart", {}).get("planets", [])}
    planets2 = {p["id"]: p for p in chart2.get("natalChart", {}).get("planets", [])}
    moon1_sign = planets1.get(2, {}).get("signId", sign1_id)
    moon2_sign = planets2.get(2, {}).get("signId", sign2_id)
    venus1_sign = planets1.get(6, {}).get("signId", sign1_id)
    venus2_sign = planets2.get(6, {}).get("signId", sign2_id)
    mars1_sign = planets1.get(3, {}).get("signId", sign1_id)
    mars2_sign = planets2.get(3, {}).get("signId", sign2_id)

    asc_diff = (sign2_id - sign1_id + 12) % 12
    moon_diff = (moon2_sign - moon1_sign + 12) % 12

    if elem1 == elem2:
        elem_score = 96
        elem_title = f"ธาตุ{elem1}ร่วมประสาน"
        elem_desc = f"ทั้งคู่เป็นคนธาตุ{elem1}เหมือนกัน มีเคมีที่จูนติดง่าย มีความเข้าใจในธรรมชาติของกันและกันโดยแทบไม่ต้องเอ่ยปาก"
    elif (elem1 in ("ไฟ", "ลม") and elem2 in ("ไฟ", "ลม")):
        elem_score = 92
        elem_title = f"ธาตุ{elem1}หนุนธาตุ{elem2} (ลมโหมไฟให้รุ่งโรจน์)"
        elem_desc = f"ธาตุลมช่วยพัดให้ธาตุไฟเจิดจรัส เปี่ยมไปด้วยพลังความคิดสร้างสรรค์ เป็นแรงบันดาลใจและพลังผลักดันให้กันและกันก้าวหน้า"
    elif (elem1 in ("ดิน", "น้ำ") and elem2 in ("ดิน", "น้ำ")):
        elem_score = 92
        elem_title = f"ธาตุ{elem1}คู่ธาตุ{elem2} (ดินโอบอุ้มน้ำ ชุ่มฉ่ำงอกเงย)"
        elem_desc = f"ธาตุดินให้ความมั่นคง ธาตุน้ำหล่อเลี้ยงความชุ่มเย็น อยู่ด้วยกันแล้วร่มเย็น เป็นคู่ที่ร่วมกันสร้างฐานะและทรัพย์สินได้อย่างยั่งยืน"
    elif (elem1 == "ไฟ" and elem2 == "น้ำ") or (elem1 == "น้ำ" and elem2 == "ไฟ"):
        elem_score = 75
        elem_title = f"ธาตุ{elem1}กับธาตุ{elem2} (ไฟกับน้ำ ดุลยภาพที่ต้องใช้ความเข้าใจ)"
        elem_desc = f"ฝ่ายหนึ่งกระตือรือร้นดั่งเปลวไฟ อีกฝ่ายอ่อนโยนลึกซึ้งดั่งสายน้ำ หากใช้น้ำเย็นเข้าลูบและใช้ไฟสร้างพลังบวก จะเป็นคู่ที่ลงตัวอย่างน่าอัศจรรย์"
    else:
        elem_score = 78
        elem_title = f"ธาตุ{elem1}กับธาตุ{elem2} (ดินกับลม ต่างมุมมองที่เติมเต็ม)"
        elem_desc = f"คนหนึ่งหนักแน่นเป็นจริง อีกคนคล่องแคล่วเปี่ยมจินตนาการ ต้องเปิดใจรับฟังและจัดสรรบทบาทให้เกื้อหนุนกันอย่างชัดเจน"

    ASPECT_DATA = {
        0: ("ตนุ-ตนุ (สถิตราศีเดียวกัน)", 94, "คู่เคมีตรงกันดั่งกระจกเงา มีรสนิยมและความชอบคล้ายคลึงกัน"),
        1: ("ตนุ-กดุมภะ (ภพการเงิน)", 82, "คู่สร้างฐานะ ส่งเสริมการออม การลงทุน และการมีทรัพย์สินร่วมกัน"),
        2: ("ตนุ-สหัชชะ (โยคหน้า 60°)", 88, "คู่มิตรภาพคู่คิด ปรึกษาหารือกันได้ทุกเรื่อง คุยกันไม่มีเบื่อ"),
        3: ("ตนุ-พันธุ (จตุโกณ 90°)", 84, "คู่รากฐานครอบครัว มุ่งสร้างความมั่นคงและหลักแหล่งที่อบอุ่น"),
        4: ("ตนุ-ปุตตะ (ตรีโกณ 120°)", 95, "คู่บุพเพสันนิวาส เกื้อกูลโชคลาภ นำพาความสุขสดชื่นและไอเดียใหม่ๆ สู่ชีวิต"),
        5: ("ตนุ-อริ (ภพ 6)", 72, "คู่ขัดเกลาบททดสอบ มีข้อต่างทางทัศนคติ ต้องใช้ความอ่อนโยนและการยอมรับข้อบกพร่อง"),
        6: ("ตนุ-ปัตนิ (เล็งตรงข้าม 180°)", 93, "คู่สร้างคู่สม (ปัตนิ) เติมเต็มสิ่งที่อีกฝ่ายขาดหาย ดั่งหยินหยางที่สมดุล"),
        7: ("ตนุ-มรณะ (ภพ 8)", 70, "คู่เรียนรู้จิตวิญญาณ ความรักลึกซึ้งแต่อาจต้องผ่านบททดสอบเพื่อพิสูจน์ความจริงใจ"),
        8: ("ตนุ-ศุภะ (ตรีโกณ 120°)", 96, "คู่บุญบารมีค้ำจุนศีลธรรม นำพาความเจริญก้าวหน้า ผู้ใหญ่ทั้งสองฝ่ายให้ความเมตตา"),
        9: ("ตนุ-กัมมะ (จตุโกณ 90°)", 86, "คู่ผลงานและเกียรติยศ ช่วยส่งเสริมการงานและเป้าหมายชีวิตให้ประสบความสำเร็จ"),
        10: ("ตนุ-ลาภะ (โยคหลัง 60°)", 90, "คู่โชคลาภและความมั่งคั่ง เข้ามาเพื่อเพิ่มพูนสิ่งดีๆ นำพาลู่ทางรายได้ใหม่ๆ"),
        11: ("ตนุ-วินาศ (ภพ 12)", 73, "คู่เบื้องหลังความสำเร็จ ต้องให้พื้นที่ส่วนตัวแก่กัน และไม่เก็บความรู้สึกไว้คนเดียว")
    }
    aspect_title, aspect_base_score, aspect_desc = ASPECT_DATA.get(asc_diff, ("คู่สัมพันธ์แห่งโชคชะตา", 80, "เกื้อหนุนดวงชะตาตามวาสนา"))

    moon_harmony = 90 if moon_diff in (0, 4, 6, 8) else 82 if moon_diff in (2, 10) else 74

    vm_diff1 = abs(venus1_sign - mars2_sign) % 12
    vm_diff2 = abs(venus2_sign - mars1_sign) % 12
    romantic_attraction = 92 if (vm_diff1 in (0, 4, 6, 8) or vm_diff2 in (0, 4, 6, 8)) else 80

    love_score = round((aspect_base_score * 0.45 + moon_harmony * 0.35 + romantic_attraction * 0.20))
    wealth_score = round((elem_score * 0.40 + (92 if asc_diff in (1, 3, 4, 8, 10) else 78) * 0.60))
    career_score = round(((94 if asc_diff in (2, 8, 9, 10) else 80) * 0.60 + elem_score * 0.40))
    family_score = round(((95 if asc_diff in (0, 3, 4, 6, 8) else 76) * 0.60 + moon_harmony * 0.40))

    if relationship_type == "business":
        overall_score = round(career_score * 0.45 + wealth_score * 0.35 + love_score * 0.10 + family_score * 0.10)
    elif relationship_type == "friend":
        overall_score = round(love_score * 0.35 + career_score * 0.30 + family_score * 0.20 + wealth_score * 0.15)
    else:
        overall_score = round(love_score * 0.40 + wealth_score * 0.25 + family_score * 0.20 + career_score * 0.15)

    if overall_score >= 90:
        tier_title = "👑 คู่บุญบารมีดั่งบุพเพสันนิวาส (Soulmates)"
        badge_label = "ระดับสูงสุด • คู่แท้ 🌟🌟🌟🌟"
        summary_quote = f"ดวงชะตาของ {name1} และ {name2} มีสายใยวาสนาเกื้อหนุนดั่งบุพเพสันนิวาส จิตวิญญาณและธาตุสอดประสาน อยู่ด้วยกันแล้วมีแต่ความเจริญรุ่งเรืองและอบอุ่นใจ"
    elif overall_score >= 82:
        tier_title = "💖 คู่แท้เกื้อกูลสร้างอนาคต (Destined Harmony)"
        badge_label = "ดีเยี่ยม • เกื้อหนุน 🌟🌟🌟"
        summary_quote = f"ดวงชะตาของทั้งสองส่งเสริมกันอย่างเด่นชัด เป็นคู่คิดที่ช่วยกันสร้างฐานะ ดึงดูดพลังงานบวกและช่วยให้ชีวิตก้าวหน้าอย่างมั่นคง"
    elif overall_score >= 74:
        tier_title = "🌿 คู่มิตรเพื่อนแท้ปรับจูนลงตัว (Supportive Companions)"
        badge_label = "ราบรื่น • มิตรภาพแน่นแฟ้น 🌟🌟"
        summary_quote = f"มีความสัมพันธ์ที่สบายใจเหมือนเพื่อนสนิทคู่คิด สื่อสารกันด้วยเหตุผล ปรับความเข้าใจได้เร็วและช่วยเหลือกันในยามจำเป็น"
    else:
        tier_title = "🛡️ คู่พัฒนาจิตวิญญาณร่วมกัน (Karmic Growth)"
        badge_label = "มีบททดสอบ • เสริมสติ 🌟"
        summary_quote = f"มีความแตกต่างในบางมุมมองซึ่งเป็นโอกาสอันดีที่จะได้เรียนรู้และเติบโต เพียงให้เกียรติและเปิดใจรับฟัง จะเปลี่ยนอุปสรรคเป็นความผูกพันที่แน่นแฟ้น"

    strengths = [
        f"เคมีธาตุกำเนิด ({elem1} + {elem2}): {elem_desc}",
        f"ความผูกพันเชิงภพชะตา: {aspect_desc}",
        f"ความสอดคล้องด้านอารมณ์: ดวงจันทร์ส่งอิทธิพลให้รับรู้อารมณ์ของอีกฝ่ายได้ไวและเข้าใจกันง่าย"
    ]

    cautions = [
        "เมื่อมีความเห็นต่าง ให้หลีกเลี่ยงการใช้น้ำเสียงประชดประชันหรือการเงียบใส่กัน",
        "ควรเปิดใจพูดคุยเรื่องความคาดหวังในอนาคตและการจัดสรรงบประมาณร่วมกันอย่างสม่ำเสมอ"
    ]

    lucky_colors_couple = ["สีขาวครีมมงคล (ความบริสุทธิ์ใจ)", "สีชมพูโรสโกลด์ (เสน่ห์เมตตา)", "สีเขียวมรกต (ความอุดมสมบูรณ์)"]
    merit_advice = "ร่วมกันทำบุญถวายของเป็นคู่ เช่น แจกันดอกไม้คู่, หลอดไฟคู่, หรือร่วมบริจาคทำบุญปล่อยปลา จะช่วยส่งเสริมให้ความสัมพันธ์สว่างไสวและราบรื่นยิ่งขึ้น"

    wedding_muhurta = compute_wedding_muhurta(person1_dict, person2_dict, days_ahead=365, top_n=5)

    return {
        "person1": {
            "name": name1,
            "ascendant": asc1.get("signName", "เมษ"),
            "ascendantId": sign1_id,
            "element": elem1,
            "zodiacLabel": sign1_name,
            "birthDate": person1_dict.get("birthDate", "1995-05-15")
        },
        "person2": {
            "name": name2,
            "ascendant": asc2.get("signName", "ตุลย์"),
            "ascendantId": sign2_id,
            "element": elem2,
            "zodiacLabel": sign2_name,
            "birthDate": person2_dict.get("birthDate", "1996-08-12")
        },
        "relationshipType": relationship_type,
        "overallScore": overall_score,
        "tierTitle": tier_title,
        "badgeLabel": badge_label,
        "tier": {
            "title": tier_title,
            "badge": badge_label
        },
        "summaryQuote": summary_quote,
        "aspectTitle": aspect_title,
        "aspectMeaning": aspect_desc,
        "elementTitle": elem_title,
        "elementMeaning": elem_desc,
        "scores": {
            "love": love_score,
            "wealth": wealth_score,
            "career": career_score,
            "family": family_score
        },
        "strengths": strengths,
        "cautions": cautions,
        "luckyColors": lucky_colors_couple,
        "meritAdvice": merit_advice,
        "weddingMuhurta": wedding_muhurta
    }


def compute_wedding_muhurta(person1_dict: dict, person2_dict: dict, days_ahead: int = 365, top_n: int = 5) -> dict:
    """
    Compute auspicious Thai wedding muhurta (ฤกษ์มงคลสมรส) across the next 365 days.
    Selects the top N best dates based on classical Thai astrology:
      1. Auspicious Nakshatra (ฤกษ์บน: เทวีฤกษ์, มหัทธโนฤกษ์, ภูมิปาโลฤกษ์, ราชาฤกษ์)
      2. Auspicious Tithi (ดิถีมงคล: ข้างขึ้น 2,3,5,7,8,9,10,11,13,14,15 ค่ำ / แรมมงคล; เลี่ยงวันดับ/อมาวสี)
      3. Taksa purity (ปลอดวันกาลกิณีประจำวันเกิดของทั้งเจ้าบ่าวและเจ้าสาว 100%)
      4. Benefic planetary alignment (ดาวพฤหัสบดี ๕ และ ดาวศุกร์ ๖ ส่งกระแสหนุนลัคนาคู่)
      5. Auspicious sub-time windows (เวลาสวมแหวนพิธีสงฆ์ & เวลาส่งตัว)
    """
    name1 = (person1_dict.get("name") or "คุณ").strip()
    name2 = (person2_dict.get("name") or "หวานใจ").strip()

    def _parse_bdate(d_val, default="1995-08-12"):
        if not d_val:
            return default
        m = re.search(r'\b(\d{4})[-/](\d{1,2})[-/](\d{1,2})\b', str(d_val))
        if m:
            y, mth, d = int(m.group(1)), int(m.group(2)), int(m.group(3))
            if y > 2400: y -= 543
            return f"{y:04d}-{mth:02d}-{d:02d}"
        return default

    bdate1_str = _parse_bdate(person1_dict.get("birthDate") or person1_dict.get("birth_date"), "1995-08-12")
    bdate2_str = _parse_bdate(person2_dict.get("birthDate") or person2_dict.get("birth_date"), "1997-02-14")

    try:
        dt1 = datetime.datetime.strptime(bdate1_str, "%Y-%m-%d").date()
    except Exception:
        dt1 = datetime.date(1995, 8, 12)
    try:
        dt2 = datetime.datetime.strptime(bdate2_str, "%Y-%m-%d").date()
    except Exception:
        dt2 = datetime.date(1997, 2, 14)

    w1 = dt1.weekday()
    w2 = dt2.weekday()

    KALAKINI_MAP = {0: 6, 1: 0, 2: 1, 3: 5, 4: 2, 5: 3, 6: 4}
    kala1 = KALAKINI_MAP.get(w1, -1)
    kala2 = KALAKINI_MAP.get(w2, -1)

    SRI_MAP = {0: 2, 1: 3, 2: 5, 3: 6, 4: 0, 5: 4, 6: 1}
    MONTRI_MAP = {0: 5, 1: 6, 2: 0, 3: 4, 4: 1, 5: 3, 6: 2}

    thai_days = ["จันทร์", "อังคาร", "พุธ", "พฤหัสบดี", "ศุกร์", "เสาร์", "อาทิตย์"]
    thai_full_days = ["วันจันทร์", "วันอังคาร", "วันพุธ", "วันพฤหัสบดี", "วันศุกร์", "วันเสาร์", "วันอาทิตย์"]
    thai_months = ["", "ม.ค.", "ก.พ.", "มี.ค.", "เม.ย.", "พ.ค.", "มิ.ย.", "ก.ค.", "ส.ค.", "ก.ย.", "ต.ค.", "พ.ย.", "ธ.ค."]
    thai_full_months = ["", "มกราคม", "กุมภาพันธ์", "มีนาคม", "เมษายน", "พฤษภาคม", "มิถุนายน", "กรกฎาคม", "สิงหาคม", "กันยายน", "ตุลาคม", "พฤศจิกายน", "ธันวาคม"]

    chart1 = get_horoscope(person1_dict)
    chart2 = get_horoscope(person2_dict)
    asc1 = chart1.get("natalChart", {}).get("ascendant", {}).get("signId", 0)
    asc2 = chart2.get("natalChart", {}).get("ascendant", {}).get("signId", 6)

    MUHURTA_CATEGORY = {
        0: ("ทลิทโทฤกษ์", "ฤกษ์ขอความเมตตา", 70, False, "สีขาวมุก"),
        1: ("มหัทธโนฤกษ์", "ฤกษ์เศรษฐี ทรัพย์สินมั่งคั่ง ร่ำรวย", 95, True, "สีทองแชมเปญ • สีเขียวเหนี่ยวทรัพย์"),
        2: ("โจโรฤกษ์", "ฤกษ์ช่วงชิง", 40, False, "สีเทา"),
        3: ("ภูมิปาโลฤกษ์", "ฤกษ์แผ่นดิน มั่นคง ตั้งหลักปักฐาน อบอุ่น", 93, True, "สีน้ำตาลอบอุ่น • สีทองคำ"),
        4: ("เทศาตรีฤกษ์", "ฤกษ์เดินทาง บันเทิง", 65, False, "สีส้ม"),
        5: ("เทวีฤกษ์", "ฤกษ์ราชินี เสน่หา ความรักสมหวัง สันติสุขในเรือนหอ", 98, True, "สีชมพูโรสโกลด์ • สีครีมละมุน"),
        6: ("เพชฌฆาตฤกษ์", "ฤกษ์เด็ดขาด", 35, False, "สีแดงเข้ม"),
        7: ("ราชาฤกษ์", "ฤกษ์เกียรติยศ ผู้นำ สง่างาม มั่นคง มีผู้อุปถัมภ์", 94, True, "สีทองราชวงศ์ • สีแดงมงคล"),
        8: ("สมโณฤกษ์", "ฤกษ์สงบ ร่มเย็น", 75, False, "สีเหลืองนวล")
    }

    now_th = datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=7)
    start_dt = now_th.date() + datetime.timedelta(days=1)
    scan_limit = max(30, min(days_ahead, 400))

    candidates = []
    for offset in range(scan_limit):
        cur_date = start_dt + datetime.timedelta(days=offset)
        cur_w = cur_date.weekday()

        if cur_w == kala1 or cur_w == kala2:
            continue

        jd = date_to_julian_day(cur_date.year, cur_date.month, cur_date.day, 9, 9)
        planets = {p["id"]: p for p in calculate_planets(jd)}

        sun_deg = planets[1]["degree"]
        moon_deg = planets[2]["degree"]
        jup_sign = planets[5]["signId"]
        ven_sign = planets[6]["signId"]

        nak_idx = int(moon_deg / (360.0 / 27.0)) % 27
        cat_idx = nak_idx % 9
        cat_name, cat_desc, base_score, is_wedding_auspicious, lucky_col = MUHURTA_CATEGORY[cat_idx]

        if not is_wedding_auspicious:
            continue

        diff = (moon_deg - sun_deg + 360.0) % 360.0
        tithi_num = int(diff / 12.0) + 1
        if tithi_num <= 15:
            paksha = f"ขึ้น {tithi_num} ค่ำ"
            is_waxing = True
            t_sub = tithi_num
        else:
            paksha = f"แรม {tithi_num - 15} ค่ำ"
            is_waxing = False
            t_sub = tithi_num - 15

        if tithi_num == 30 or t_sub in (1, 14):
            continue

        score = base_score

        if is_waxing:
            if t_sub in (5, 9, 10, 11, 15):
                score += 5
            elif t_sub in (2, 3, 7, 8, 12, 13):
                score += 3
        else:
            if t_sub in (2, 3, 7, 8, 10):
                score += 3

        if cur_w == 4:
            score += 5
        elif cur_w == 3:
            score += 5
        elif cur_w == 0:
            score += 3
        elif cur_w == 6:
            score += 2

        if cur_w == SRI_MAP.get(w1) or cur_w == SRI_MAP.get(w2):
            score += 4
        if cur_w == MONTRI_MAP.get(w1) or cur_w == MONTRI_MAP.get(w2):
            score += 3

        jup_diff1 = (jup_sign - asc1 + 12) % 12
        jup_diff2 = (jup_sign - asc2 + 12) % 12
        if jup_diff1 in (0, 3, 4, 6, 8, 10): score += 3
        if jup_diff2 in (0, 3, 4, 6, 8, 10): score += 3

        ven_diff1 = (ven_sign - asc1 + 12) % 12
        ven_diff2 = (ven_sign - asc2 + 12) % 12
        if ven_diff1 not in (5, 7, 11): score += 2
        if ven_diff2 not in (5, 7, 11): score += 2

        blessings = {
            "เทวีฤกษ์": "เกื้อกูลความรักเสน่หา เมตตามหานิยม สันติสุขในครอบครัวราบรื่นยาวนาน",
            "มหัทธโนฤกษ์": "เกื้อกูลความมั่งคั่งร่ำรวย ทรัพย์สินเงินทองไหลมาเทมา สร้างฐานะมั่นคง",
            "ภูมิปาโลฤกษ์": "เกื้อกูลความมั่นคงถาวร ปักหลักสร้างครอบครัวอบอุ่น มีที่อยู่อาศัยร่มเย็น",
            "ราชาฤกษ์": "เกื้อกูลเกียรติยศชื่อเสียง มีผู้ใหญ่สนับสนุนค้ำชู บารมีส่งเสริมคู่ชะตา"
        }

        full_d = f"{thai_full_days[cur_w]}ที่ {cur_date.day} {thai_full_months[cur_date.month]} พ.ศ. {cur_date.year + 543}"
        candidates.append({
            "date": cur_date.strftime("%Y-%m-%d"),
            "dayName": thai_days[cur_w],
            "displayDate": f"วัน{thai_days[cur_w]}ที่ {cur_date.day} {thai_months[cur_date.month]} {cur_date.year + 543}",
            "fullDate": full_d,
            "thaiDate": full_d,
            "paksha": paksha,
            "muhurtaCategory": cat_name,
            "nakshatra": cat_name,
            "nakshatraMeaning": cat_desc,
            "muhurtaMeaning": cat_desc,
            "score": min(score, 99),
            "morningWindow": "09:09 - 10:29 น. (มงคลสวมแหวน & พิธีสงฆ์)",
            "afternoonWindow": "14:19 - 15:49 น. (มงคลส่งตัวเข้าเรือนหอ)",
            "luckyColor": lucky_col,
            "blessing": blessings.get(cat_name, "ดวงดาวเกื้อหนุนให้ชีวิตคู่ร่มเย็นเป็นสุข"),
            "highlights": [
                "ปลอดวันกาลกิณีตามหลักทักษาของทั้งสองฝ่าย 100%",
                f"จันทร์เสวย{cat_name} ({cat_desc})",
                f"ดิถีมงคล: {paksha} ไร้ดาวบาปเคราะห์เบียน",
                blessings.get(cat_name, "ดวงดาวเกื้อหนุนให้ชีวิตคู่ร่มเย็นเป็นสุข")
            ]
        })

    candidates.sort(key=lambda x: -x["score"])

    top_dates = []
    for c in candidates:
        dt = datetime.datetime.strptime(c["date"], "%Y-%m-%d").date()
        if not any(abs((dt - datetime.datetime.strptime(sel["date"], "%Y-%m-%d").date()).days) < 14 for sel in top_dates):
            c["rank"] = len(top_dates) + 1
            top_dates.append(c)
            if len(top_dates) == top_n:
                break

    if len(top_dates) < top_n:
        for c in candidates:
            if c not in top_dates:
                c["rank"] = len(top_dates) + 1
                top_dates.append(c)
                if len(top_dates) == top_n:
                    break

    kala1_text = thai_full_days[kala1] if kala1 >= 0 else "ไม่มี"
    kala2_text = thai_full_days[kala2] if kala2 >= 0 else "ไม่มี"

    return {
        "person1": {
            "name": name1,
            "birthDate": bdate1_str,
            "weekday": thai_full_days[w1],
            "kalakiniDay": kala1_text
        },
        "person2": {
            "name": name2,
            "birthDate": bdate2_str,
            "weekday": thai_full_days[w2],
            "kalakiniDay": kala2_text
        },
        "scannedDays": scan_limit,
        "totalAuspiciousFound": len(candidates),
        "topDates": top_dates,
        "luckyThemeColors": ["ชมพูโรสโกลด์ (Rose Gold)", "ครีมงาช้างมงคล (Ivory Cream)", "ทองคำประกาย (Warm Champagne Gold)"],
        "summaryBlessing": "ขออำนวยพรให้คู่บ่าวสาวครองเรือนเคียงคู่ร่มเย็นเป็นสุข ปรารถนาสิ่งใดขอให้สำเร็จ มั่งคั่งด้วยทรัพย์สินบริวาร และมีความรักที่ยืนยาวตราบเท่านาน ✨",
        "kalakiniRule": f"คัดกรองปลอดวันกาลกิณีของ {name1} ({kala1_text}) และ {name2} ({kala2_text}) 100%"
    }


