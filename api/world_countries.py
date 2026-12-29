#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Complete World Countries Database for Transit Horoscope Calculation (Optional Abroad Mode).
Contains all 196 sovereign countries and major territories outside Thailand with:
  - Thai name (th)
  - English name (en)
  - Primary city / capital (capital)
  - Flag emoji (flag)
  - Reference coordinates (lat, lng)
  - Standard UTC timezone offset in hours (tz)
  - Popular flag for Thai users abroad (popular)
  - Common Thai/English aliases for LINE OA chat parsing
"""

WORLD_COUNTRIES = [
    # --- Popular destinations for Thais abroad (also included in full list) ---
    {"th": "ญี่ปุ่น", "en": "Japan", "capital": "โตเกียว", "flag": "🇯🇵", "lat": 35.6762, "lng": 139.6503, "tz": 9.0, "popular": True, "aliases": ["tokyo", "โตเกียว", "โอซาก้า", "osaka", "jp"]},
    {"th": "เกาหลีใต้", "en": "South Korea", "capital": "โซล", "flag": "🇰🇷", "lat": 37.5665, "lng": 126.9780, "tz": 9.0, "popular": True, "aliases": ["เกาหลี", "korea", "seoul", "โซล", "kr"]},
    {"th": "สิงคโปร์", "en": "Singapore", "capital": "สิงคโปร์", "flag": "🇸🇬", "lat": 1.3521, "lng": 103.8198, "tz": 8.0, "popular": True, "aliases": ["sg"]},
    {"th": "ไต้หวัน", "en": "Taiwan", "capital": "ไทเป", "flag": "🇹🇼", "lat": 25.0330, "lng": 121.5654, "tz": 8.0, "popular": True, "aliases": ["ไทเป", "taipei", "tw"]},
    {"th": "ฮ่องกง", "en": "Hong Kong", "capital": "ฮ่องกง", "flag": "🇭🇰", "lat": 22.3193, "lng": 114.1694, "tz": 8.0, "popular": True, "aliases": ["hk"]},
    {"th": "สหรัฐอเมริกา", "en": "United States", "capital": "วอชิงตัน ดี.ซี.", "flag": "🇺🇸", "lat": 38.9072, "lng": -77.0369, "tz": -5.0, "popular": True, "aliases": ["อเมริกา", "เมกา", "สหรัฐ", "usa", "us", "america", "new york", "นิวยอร์ก", "แอลเอ", "la"]},
    {"th": "สหราชอาณาจักร", "en": "United Kingdom", "capital": "ลอนดอน", "flag": "🇬🇧", "lat": 51.5074, "lng": -0.1278, "tz": 0.0, "popular": True, "aliases": ["อังกฤษ", "uk", "england", "britain", "london", "ลอนดอน"]},
    {"th": "ออสเตรเลีย", "en": "Australia", "capital": "แคนเบอร์รา / ซิดนีย์", "flag": "🇦🇺", "lat": -33.8688, "lng": 151.2093, "tz": 10.0, "popular": True, "aliases": ["ออส", "ซิดนีย์", "เมลเบิร์น", "sydney", "melbourne", "au"]},
    {"th": "เยอรมนี", "en": "Germany", "capital": "เบอร์ลิน", "flag": "🇩🇪", "lat": 52.5200, "lng": 13.4050, "tz": 1.0, "popular": True, "aliases": ["เยอรมัน", "berlin", "เบอร์ลิน", "de"]},
    {"th": "ฝรั่งเศส", "en": "France", "capital": "ปารีส", "flag": "🇫🇷", "lat": 48.8566, "lng": 2.3522, "tz": 1.0, "popular": True, "aliases": ["ปารีส", "paris", "fr"]},
    {"th": "สวิตเซอร์แลนด์", "en": "Switzerland", "capital": "เบิร์น / ซูริก", "flag": "🇨🇭", "lat": 46.9480, "lng": 7.4474, "tz": 1.0, "popular": True, "aliases": ["สวิส", "สวิต", "swiss", "zurich", "ซูริก", "ch"]},
    {"th": "แคนาดา", "en": "Canada", "capital": "ออตตาวา / โทรอนโต", "flag": "🇨🇦", "lat": 45.4215, "lng": -75.6972, "tz": -5.0, "popular": True, "aliases": ["toronto", "vancouver", "แวนคูเวอร์", "ca"]},
    {"th": "นิวซีแลนด์", "en": "New Zealand", "capital": "เวลลิงตัน / โอ๊คแลนด์", "flag": "🇳🇿", "lat": -36.8485, "lng": 174.7633, "tz": 12.0, "popular": True, "aliases": ["auckland", "nz"]},
    {"th": "จีน", "en": "China", "capital": "ปักกิ่ง", "flag": "🇨🇳", "lat": 39.9042, "lng": 116.4074, "tz": 8.0, "popular": True, "aliases": ["ประเทศจีน", "ปักกิ่ง", "เซี่ยงไฮ้", "beijing", "shanghai", "cn"]},
    {"th": "มาเลเซีย", "en": "Malaysia", "capital": "กัวลาลัมเปอร์", "flag": "🇲🇾", "lat": 3.1390, "lng": 101.6869, "tz": 8.0, "popular": True, "aliases": ["มาเลย์", "kl", "kuala lumpur", "my"]},
    {"th": "เวียดนาม", "en": "Vietnam", "capital": "ฮานอย", "flag": "🇻🇳", "lat": 21.0285, "lng": 105.8542, "tz": 7.0, "popular": True, "aliases": ["ฮานอย", "โฮจิมินห์", "vn"]},
    {"th": "สหรัฐอาหรับเอมิเรตส์", "en": "United Arab Emirates", "capital": "อาบูดาบี / ดูไบ", "flag": "🇦🇪", "lat": 25.2048, "lng": 55.2708, "tz": 4.0, "popular": True, "aliases": ["ดูไบ", "dubai", "uae", "อาบูดาบี", "ae"]},
    {"th": "เนเธอร์แลนด์", "en": "Netherlands", "capital": "อัมสเตอร์ดัม", "flag": "🇳🇱", "lat": 52.3676, "lng": 4.9041, "tz": 1.0, "popular": True, "aliases": ["ฮอลแลนด์", "holland", "amsterdam", "nl"]},
    {"th": "สวีเดน", "en": "Sweden", "capital": "สตอกโฮล์ม", "flag": "🇸🇪", "lat": 59.3293, "lng": 18.0686, "tz": 1.0, "popular": True, "aliases": ["stockholm", "se"]},
    {"th": "นอร์เวย์", "en": "Norway", "capital": "ออสโล", "flag": "🇳🇴", "lat": 59.9139, "lng": 10.7522, "tz": 1.0, "popular": True, "aliases": ["oslo", "no"]},

    # --- All other countries & territories worldwide (Alphabetical by English / Thai) ---
    {"th": "อัฟกานิสถาน", "en": "Afghanistan", "capital": "คาบูล", "flag": "🇦🇫", "lat": 34.5553, "lng": 69.2075, "tz": 4.5},
    {"th": "แอลเบเนีย", "en": "Albania", "capital": "ติรานา", "flag": "🇦🇱", "lat": 41.3275, "lng": 19.8187, "tz": 1.0},
    {"th": "แอลจีเรีย", "en": "Algeria", "capital": "แอลเจียร์", "flag": "🇩🇿", "lat": 36.7538, "lng": 3.0588, "tz": 1.0},
    {"th": "อันดอร์รา", "en": "Andorra", "capital": "อันดอร์ราลาเวลลา", "flag": "🇦🇩", "lat": 42.5063, "lng": 1.5218, "tz": 1.0},
    {"th": "แองโกลา", "en": "Angola", "capital": "ลูอันดา", "flag": "🇦🇴", "lat": -8.8390, "lng": 13.2894, "tz": 1.0},
    {"th": "แอนติกาและบาร์บูดา", "en": "Antigua and Barbuda", "capital": "เซนต์จอนส์", "flag": "🇦🇬", "lat": 17.1274, "lng": -61.8468, "tz": -4.0},
    {"th": "อาร์เจนตินา", "en": "Argentina", "capital": "บัวโนสไอเรส", "flag": "🇦🇷", "lat": -34.6037, "lng": -58.3816, "tz": -3.0},
    {"th": "อาร์เมเนีย", "en": "Armenia", "capital": "เยเรวาน", "flag": "🇦🇲", "lat": 40.1792, "lng": 44.4991, "tz": 4.0},
    {"th": "ออสเตรีย", "en": "Austria", "capital": "เวียนนา", "flag": "🇦🇹", "lat": 48.2082, "lng": 16.3738, "tz": 1.0, "aliases": ["เวียนนา", "vienna"]},
    {"th": "อาเซอร์ไบจาน", "en": "Azerbaijan", "capital": "บากู", "flag": "🇦🇿", "lat": 40.4093, "lng": 49.8671, "tz": 4.0},
    {"th": "บาฮามาส", "en": "Bahamas", "capital": "แนสซอ", "flag": "🇧🇸", "lat": 25.0343, "lng": -77.3963, "tz": -5.0},
    {"th": "บาห์เรน", "en": "Bahrain", "capital": "มานามา", "flag": "🇧🇭", "lat": 26.2285, "lng": 50.5860, "tz": 3.0},
    {"th": "บังกลาเทศ", "en": "Bangladesh", "capital": "ธากา", "flag": "🇧🇩", "lat": 23.8103, "lng": 90.4125, "tz": 6.0},
    {"th": "บาร์เบโดส", "en": "Barbados", "capital": "บริดจ์ทาวน์", "flag": "🇧🇧", "lat": 13.1132, "lng": -59.5988, "tz": -4.0},
    {"th": "เบลารุส", "en": "Belarus", "capital": "มินสก์", "flag": "🇧🇾", "lat": 53.9006, "lng": 27.5590, "tz": 3.0},
    {"th": "เบลเยียม", "en": "Belgium", "capital": "บรัสเซลส์", "flag": "🇧🇪", "lat": 50.8503, "lng": 4.3517, "tz": 1.0, "aliases": ["บรัสเซลส์", "brussels"]},
    {"th": "เบลีซ", "en": "Belize", "capital": "เบลโมแพน", "flag": "🇧🇿", "lat": 17.2510, "lng": -88.7590, "tz": -6.0},
    {"th": "เบนิน", "en": "Benin", "capital": "ปอร์โต-โนโว", "flag": "🇧🇯", "lat": 6.4969, "lng": 2.6289, "tz": 1.0},
    {"th": "ภูฏาน", "en": "Bhutan", "capital": "ทิมพู", "flag": "🇧🇹", "lat": 27.4728, "lng": 89.6393, "tz": 6.0},
    {"th": "โบลิเวีย", "en": "Bolivia", "capital": "ลาปาซ", "flag": "🇧🇴", "lat": -16.4897, "lng": -68.1193, "tz": -4.0},
    {"th": "บอสเนียและเฮอร์เซโกวีนา", "en": "Bosnia and Herzegovina", "capital": "ซาราเยโว", "flag": "🇧🇦", "lat": 43.8563, "lng": 18.4131, "tz": 1.0, "aliases": ["บอสเนีย"]},
    {"th": "บอตสวานา", "en": "Botswana", "capital": "กาโบโรเน", "flag": "🇧🇼", "lat": -24.6282, "lng": 25.9231, "tz": 2.0},
    {"th": "บราซิล", "en": "Brazil", "capital": "บราซิเลีย / เซาเปาโล", "flag": "🇧🇷", "lat": -15.7975, "lng": -47.8919, "tz": -3.0},
    {"th": "บรูไน", "en": "Brunei", "capital": "บันดาร์เสรีเบกาวัน", "flag": "🇧🇳", "lat": 4.9031, "lng": 114.9398, "tz": 8.0},
    {"th": "บัลแกเรีย", "en": "Bulgaria", "capital": "โซเฟีย", "flag": "🇧🇬", "lat": 42.6977, "lng": 23.3219, "tz": 2.0},
    {"th": "บูร์กินาฟาโซ", "en": "Burkina Faso", "capital": "วากาดูกู", "flag": "🇧🇫", "lat": 12.3714, "lng": -1.5197, "tz": 0.0},
    {"th": "บุรุนดี", "en": "Burundi", "capital": "กิเตกา", "flag": "🇧🇮", "lat": -3.4264, "lng": 29.9306, "tz": 2.0},
    {"th": "กาบูเวร์ดี", "en": "Cabo Verde", "capital": "ไปรอา", "flag": "🇨🇻", "lat": 14.9330, "lng": -23.5133, "tz": -1.0, "aliases": ["เคปเวิร์ด", "cape verde"]},
    {"th": "กัมพูชา", "en": "Cambodia", "capital": "พนมเปญ", "flag": "🇰🇭", "lat": 11.5564, "lng": 104.9282, "tz": 7.0, "aliases": ["เขมร", "พนมเปญ"]},
    {"th": "แคเมอรูน", "en": "Cameroon", "capital": "ยาอุนเด", "flag": "🇨🇲", "lat": 3.8480, "lng": 11.5021, "tz": 1.0},
    {"th": "สาธารณรัฐแอฟริกากลาง", "en": "Central African Republic", "capital": "บังกี", "flag": "🇨🇫", "lat": 4.3947, "lng": 18.5582, "tz": 1.0},
    {"th": "ชาด", "en": "Chad", "capital": "เอ็นจาเมนา", "flag": "🇹🇩", "lat": 12.1348, "lng": 15.0557, "tz": 1.0},
    {"th": "ชิลี", "en": "Chile", "capital": "ซานติอาโก", "flag": "🇨🇱", "lat": -33.4489, "lng": -70.6693, "tz": -4.0},
    {"th": "โคลอมเบีย", "en": "Colombia", "capital": "โบโกตา", "flag": "🇨🇴", "lat": 4.7110, "lng": -74.0721, "tz": -5.0},
    {"th": "คอโมโรส", "en": "Comoros", "capital": "โมโรนี", "flag": "🇰🇲", "lat": -11.7172, "lng": 43.2473, "tz": 3.0},
    {"th": "สาธารณรัฐคองโก", "en": "Congo (Brazzaville)", "capital": "บราซซาวิล", "flag": "🇨🇬", "lat": -4.2634, "lng": 15.2429, "tz": 1.0, "aliases": ["คองโก"]},
    {"th": "สาธารณรัฐประชาธิปไตยคองโก", "en": "Congo (Kinshasa)", "capital": "กินชาซา", "flag": "🇨🇩", "lat": -4.4419, "lng": 15.2663, "tz": 1.0, "aliases": ["dr congo", "drc"]},
    {"th": "คอสตาริกา", "en": "Costa Rica", "capital": "ซานโฮเซ", "flag": "🇨🇷", "lat": 9.9281, "lng": -84.0907, "tz": -6.0},
    {"th": "โกตดิวัวร์", "en": "Cote d'Ivoire", "capital": "ยามูซูโกร", "flag": "🇨🇮", "lat": 6.8276, "lng": -5.2893, "tz": 0.0, "aliases": ["ไอวอรีโคสต์", "ivory coast"]},
    {"th": "โครเอเชีย", "en": "Croatia", "capital": "ซาเกร็บ", "flag": "🇭🇷", "lat": 45.8150, "lng": 15.9819, "tz": 1.0},
    {"th": "คิวบา", "en": "Cuba", "capital": "ฮาวานา", "flag": "🇨🇺", "lat": 23.1136, "lng": -82.3666, "tz": -5.0},
    {"th": "ไซปรัส", "en": "Cyprus", "capital": "นิโคเซีย", "flag": "🇨🇾", "lat": 35.1856, "lng": 33.3823, "tz": 2.0},
    {"th": "เช็กเกีย", "en": "Czech Republic", "capital": "ปราก", "flag": "🇨🇿", "lat": 50.0755, "lng": 14.4378, "tz": 1.0, "aliases": ["สาธารณรัฐเช็ก", "เช็ก", "czechia", "ปราก", "prague"]},
    {"th": "เดนมาร์ก", "en": "Denmark", "capital": "โคเปนเฮเกน", "flag": "🇩🇰", "lat": 55.6761, "lng": 12.5683, "tz": 1.0, "aliases": ["โคเปนเฮเกน", "copenhagen"]},
    {"th": "จิบูตี", "en": "Djibouti", "capital": "จิบูตี", "flag": "🇩🇯", "lat": 11.8251, "lng": 42.5903, "tz": 3.0},
    {"th": "ดอมินีกา", "en": "Dominica", "capital": "โรโซ", "flag": "🇩🇲", "lat": 15.3092, "lng": -61.3794, "tz": -4.0},
    {"th": "สาธารณรัฐโดมินิกัน", "en": "Dominican Republic", "capital": "ซานโตโดมิงโก", "flag": "🇩🇴", "lat": 18.4861, "lng": -69.9312, "tz": -4.0},
    {"th": "เอกวาดอร์", "en": "Ecuador", "capital": "กีโต", "flag": "🇪🇨", "lat": -0.1807, "lng": -78.4678, "tz": -5.0},
    {"th": "อียิปต์", "en": "Egypt", "capital": "ไคโร", "flag": "🇪🇬", "lat": 30.0444, "lng": 31.2357, "tz": 2.0, "aliases": ["ไคโร", "cairo"]},
    {"th": "เอลซัลวาดอร์", "en": "El Salvador", "capital": "ซานซัลวาดอร์", "flag": "🇸🇻", "lat": 13.6929, "lng": -89.2182, "tz": -6.0},
    {"th": "อิเควทอเรียลกินี", "en": "Equatorial Guinea", "capital": "มาลาโบ", "flag": "🇬🇶", "lat": 3.7504, "lng": 8.7371, "tz": 1.0},
    {"th": "เอริเทรีย", "en": "Eritrea", "capital": "แอสมารา", "flag": "🇪🇷", "lat": 15.3229, "lng": 38.9251, "tz": 3.0},
    {"th": "เอสโตเนีย", "en": "Estonia", "capital": "ทาลลินน์", "flag": "🇪🇪", "lat": 59.4370, "lng": 24.7536, "tz": 2.0},
    {"th": "เอสวาตีนี", "en": "Eswatini", "capital": "อึมบาบาเน", "flag": "🇸🇿", "lat": -26.3054, "lng": 31.1367, "tz": 2.0, "aliases": ["สวาซิแลนด์", "swaziland"]},
    {"th": "เอธิโอเปีย", "en": "Ethiopia", "capital": "แอดดิสอาบาบา", "flag": "🇪🇹", "lat": 9.0320, "lng": 38.7469, "tz": 3.0},
    {"th": "ฟิจิ", "en": "Fiji", "capital": "ซูวา", "flag": "🇫🇯", "lat": -18.1416, "lng": 178.4419, "tz": 12.0},
    {"th": "ฟินแลนด์", "en": "Finland", "capital": "เฮลซิงกิ", "flag": "🇫🇮", "lat": 60.1699, "lng": 24.9384, "tz": 2.0, "aliases": ["เฮลซิงกิ", "helsinki"]},
    {"th": "กาบอง", "en": "Gabon", "capital": "ลีเบรอวิล", "flag": "🇬🇦", "lat": 0.4162, "lng": 9.4673, "tz": 1.0},
    {"th": "แกมเบีย", "en": "Gambia", "capital": "บันจูล", "flag": "🇬🇲", "lat": 13.4549, "lng": -16.5790, "tz": 0.0},
    {"th": "จอร์เจีย", "en": "Georgia", "capital": "ทบิลิซี", "flag": "🇬🇪", "lat": 41.7151, "lng": 44.8271, "tz": 4.0},
    {"th": "กานา", "en": "Ghana", "capital": "อักกรา", "flag": "🇬🇭", "lat": 5.6037, "lng": -0.1870, "tz": 0.0},
    {"th": "กรีซ", "en": "Greece", "capital": "เอเธนส์", "flag": "🇬🇷", "lat": 37.9838, "lng": 23.7275, "tz": 2.0, "aliases": ["เอเธนส์", "athens"]},
    {"th": "เกรเนดา", "en": "Grenada", "capital": "เซนต์จอร์เจส", "flag": "🇬🇩", "lat": 12.0561, "lng": -61.7488, "tz": -4.0},
    {"th": "กัวเตมาลา", "en": "Guatemala", "capital": "กัวเตมาลาซิตี", "flag": "🇬🇹", "lat": 14.6349, "lng": -90.5069, "tz": -6.0},
    {"th": "กินี", "en": "Guinea", "capital": "โกนากรี", "flag": "🇬🇳", "lat": 9.6412, "lng": -13.5784, "tz": 0.0},
    {"th": "กินี-บิสเซา", "en": "Guinea-Bissau", "capital": "บิสเซา", "flag": "🇬🇼", "lat": 11.8817, "lng": -15.6178, "tz": 0.0},
    {"th": "กายอานา", "en": "Guyana", "capital": "จอร์จทาวน์", "flag": "🇬🇾", "lat": 6.8013, "lng": -58.1551, "tz": -4.0},
    {"th": "เฮติ", "en": "Haiti", "capital": "ปอร์โตแปรงซ์", "flag": "🇭🇹", "lat": 18.5944, "lng": -72.3074, "tz": -5.0},
    {"th": "ฮอนดูรัส", "en": "Honduras", "capital": "เตกูซิกัลปา", "flag": "🇭🇳", "lat": 14.0723, "lng": -87.1921, "tz": -6.0},
    {"th": "ฮังการี", "en": "Hungary", "capital": "บูดาเปสต์", "flag": "🇭🇺", "lat": 47.4979, "lng": 19.0402, "tz": 1.0, "aliases": ["บูดาเปสต์", "budapest"]},
    {"th": "ไอซ์แลนด์", "en": "Iceland", "capital": "เรคยาวิก", "flag": "🇮🇸", "lat": 64.1466, "lng": -21.9426, "tz": 0.0},
    {"th": "อินเดีย", "en": "India", "capital": "นิวเดลี", "flag": "🇮🇳", "lat": 28.6139, "lng": 77.2090, "tz": 5.5, "aliases": ["นิวเดลี", "มุมไบ", "delhi", "mumbai"]},
    {"th": "อินโดนีเซีย", "en": "Indonesia", "capital": "จาการ์ตา", "flag": "🇮🇩", "lat": -6.2088, "lng": 106.8456, "tz": 7.0, "aliases": ["อินโด", "บาหลี", "bali", "jakarta"]},
    {"th": "อิหร่าน", "en": "Iran", "capital": "เตหะราน", "flag": "🇮🇷", "lat": 35.6892, "lng": 51.3890, "tz": 3.5},
    {"th": "อิรัก", "en": "Iraq", "capital": "แบกแดด", "flag": "🇮🇶", "lat": 33.3152, "lng": 44.3661, "tz": 3.0},
    {"th": "ไอร์แลนด์", "en": "Ireland", "capital": "ดับลิน", "flag": "🇮🇪", "lat": 53.3498, "lng": -6.2603, "tz": 0.0, "aliases": ["ดับลิน", "dublin"]},
    {"th": "อิสราเอล", "en": "Israel", "capital": "เยรูซาเล็ม / เทลอาวีฟ", "flag": "🇮🇱", "lat": 31.7683, "lng": 35.2137, "tz": 2.0},
    {"th": "อิตาลี", "en": "Italy", "capital": "โรม", "flag": "🇮🇹", "lat": 41.9028, "lng": 12.4964, "tz": 1.0, "aliases": ["โรม", "มิลาน", "rome", "milan"]},
    {"th": "จาเมกา", "en": "Jamaica", "capital": "คิงส์ตัน", "flag": "🇯🇲", "lat": 17.9712, "lng": -76.7936, "tz": -5.0},
    {"th": "จอร์แดน", "en": "Jordan", "capital": "อัมมาน", "flag": "🇯🇴", "lat": 31.9454, "lng": 35.9284, "tz": 3.0},
    {"th": "คาซัคสถาน", "en": "Kazakhstan", "capital": "อัสตานา", "flag": "🇰🇿", "lat": 51.1694, "lng": 71.4491, "tz": 5.0},
    {"th": "เคนยา", "en": "Kenya", "capital": "ไนโรบี", "flag": "🇰🇪", "lat": -1.2921, "lng": 36.8219, "tz": 3.0},
    {"th": "คิริบาส", "en": "Kiribati", "capital": "ตาระวา", "flag": "🇰🇮", "lat": 1.4518, "lng": 172.9717, "tz": 12.0},
    {"th": "เกาหลีเหนือ", "en": "North Korea", "capital": "เปียงยาง", "flag": "🇰🇵", "lat": 39.0392, "lng": 125.7625, "tz": 9.0},
    {"th": "โคโซโว", "en": "Kosovo", "capital": "พริสตีนา", "flag": "🇽🇰", "lat": 42.6629, "lng": 21.1655, "tz": 1.0},
    {"th": "คูเวต", "en": "Kuwait", "capital": "คูเวตซิตี", "flag": "🇰🇼", "lat": 29.3759, "lng": 47.9774, "tz": 3.0},
    {"th": "คีร์กีซสถาน", "en": "Kyrgyzstan", "capital": "บิชเคก", "flag": "🇰🇬", "lat": 42.8746, "lng": 74.5698, "tz": 6.0},
    {"th": "ลาว", "en": "Laos", "capital": "เวียงจันทน์", "flag": "🇱🇦", "lat": 17.9757, "lng": 102.6331, "tz": 7.0, "aliases": ["สปป.ลาว", "เวียงจันทน์", "vientiane"]},
    {"th": "ลัตเวีย", "en": "Latvia", "capital": "รีกา", "flag": "🇱🇻", "lat": 56.9496, "lng": 24.1052, "tz": 2.0},
    {"th": "เลบานอน", "en": "Lebanon", "capital": "เบรุต", "flag": "🇱🇧", "lat": 33.8938, "lng": 35.5018, "tz": 2.0},
    {"th": "เลโซโท", "en": "Lesotho", "capital": "มาเซรู", "flag": "🇱🇸", "lat": -29.3167, "lng": 27.4833, "tz": 2.0},
    {"th": "ไลบีเรีย", "en": "Liberia", "capital": "มอนโรเวีย", "flag": "🇱🇷", "lat": 6.3156, "lng": -10.8074, "tz": 0.0},
    {"th": "ลิเบีย", "en": "Libya", "capital": "ตริโปลี", "flag": "🇱🇾", "lat": 32.8872, "lng": 13.1913, "tz": 2.0},
    {"th": "ลีชเทินชไตน์", "en": "Liechtenstein", "capital": "วาดุซ", "flag": "🇱🇮", "lat": 47.1410, "lng": 9.5209, "tz": 1.0},
    {"th": "ลิทัวเนีย", "en": "Lithuania", "capital": "วิลนีอุส", "flag": "🇱🇹", "lat": 54.6872, "lng": 25.2797, "tz": 2.0},
    {"th": "ลักเซมเบิร์ก", "en": "Luxembourg", "capital": "ลักเซมเบิร์ก", "flag": "🇱🇺", "lat": 49.6116, "lng": 6.1319, "tz": 1.0},
    {"th": "มาเก๊า", "en": "Macau", "capital": "มาเก๊า", "flag": "🇲🇴", "lat": 22.1987, "lng": 113.5439, "tz": 8.0, "aliases": ["macao"]},
    {"th": "มาดากัสการ์", "en": "Madagascar", "capital": "อันตานานาริโว", "flag": "🇲🇬", "lat": -18.8792, "lng": 47.5079, "tz": 3.0},
    {"th": "มาลาวี", "en": "Malawi", "capital": "ลิลองเว", "flag": "🇲🇼", "lat": -13.9626, "lng": 33.7741, "tz": 2.0},
    {"th": "มัลดีฟส์", "en": "Maldives", "capital": "มาเล", "flag": "🇲🇻", "lat": 4.1755, "lng": 73.5093, "tz": 5.0},
    {"th": "มาลี", "en": "Mali", "capital": "บามาโก", "flag": "🇲🇱", "lat": 12.6392, "lng": -8.0029, "tz": 0.0},
    {"th": "มอลตา", "en": "Malta", "capital": "วัลเลตตา", "flag": "🇲🇹", "lat": 35.8989, "lng": 14.5146, "tz": 1.0},
    {"th": "หมู่เกาะมาร์แชลล์", "en": "Marshall Islands", "capital": "มาจูโร", "flag": "🇲🇭", "lat": 7.1315, "lng": 171.1845, "tz": 12.0},
    {"th": "มอริเตเนีย", "en": "Mauritania", "capital": "นูแอกชอต", "flag": "🇲🇷", "lat": 18.0735, "lng": -15.9582, "tz": 0.0},
    {"th": "มอริเชียส", "en": "Mauritius", "capital": "พอร์ตหลุยส์", "flag": "🇲🇺", "lat": -20.1609, "lng": 57.5012, "tz": 4.0},
    {"th": "เม็กซิโก", "en": "Mexico", "capital": "เม็กซิโกซิตี", "flag": "🇲🇽", "lat": 19.4326, "lng": -99.1332, "tz": -6.0},
    {"th": "ไมโครนีเซีย", "en": "Micronesia", "capital": "ปาลีกีร์", "flag": "🇫🇲", "lat": 6.9248, "lng": 158.1610, "tz": 11.0},
    {"th": "มอลโดวา", "en": "Moldova", "capital": "คีชีเนา", "flag": "🇲🇩", "lat": 47.0105, "lng": 28.8638, "tz": 2.0},
    {"th": "โมนาโก", "en": "Monaco", "capital": "โมนาโก", "flag": "🇲🇨", "lat": 43.7384, "lng": 7.4246, "tz": 1.0},
    {"th": "มองโกเลีย", "en": "Mongolia", "capital": "อูลานบาตอร์", "flag": "🇲🇳", "lat": 47.8864, "lng": 106.9057, "tz": 8.0},
    {"th": "มอนเตเนโกร", "en": "Montenegro", "capital": "พอดกอรีตซา", "flag": "🇲🇪", "lat": 42.4304, "lng": 19.2594, "tz": 1.0},
    {"th": "โมร็อกโก", "en": "Morocco", "capital": "ราบัต", "flag": "🇲🇦", "lat": 34.0209, "lng": -6.8416, "tz": 1.0},
    {"th": "โมซัมบิก", "en": "Mozambique", "capital": "มาปูโต", "flag": "🇲🇿", "lat": -25.9692, "lng": 32.5732, "tz": 2.0},
    {"th": "เมียนมา", "en": "Myanmar", "capital": "เนปิดอว์ / ย่างกุ้ง", "flag": "🇲🇲", "lat": 16.8661, "lng": 96.1951, "tz": 6.5, "aliases": ["พม่า", "burma", "ย่างกุ้ง"]},
    {"th": "นามิเบีย", "en": "Namibia", "capital": "วินด์ฮุก", "flag": "🇳🇦", "lat": -22.5609, "lng": 17.0658, "tz": 2.0},
    {"th": "นาอูรู", "en": "Nauru", "capital": "ยาเรน", "flag": "🇳🇷", "lat": -0.5477, "lng": 166.9209, "tz": 12.0},
    {"th": "เนปาล", "en": "Nepal", "capital": "กาฐมาณฑุ", "flag": "🇳🇵", "lat": 27.7172, "lng": 85.3240, "tz": 5.75},
    {"th": "นิการากัว", "en": "Nicaragua", "capital": "มานากัว", "flag": "🇳🇮", "lat": 12.1150, "lng": -86.2362, "tz": -6.0},
    {"th": "ไนเจอร์", "en": "Niger", "capital": "นีอาเม", "flag": "🇳🇪", "lat": 13.5116, "lng": 2.1254, "tz": 1.0},
    {"th": "ไนจีเรีย", "en": "Nigeria", "capital": "อาบูจา", "flag": "🇳🇬", "lat": 9.0765, "lng": 7.3986, "tz": 1.0},
    {"th": "มาซิโดเนียเหนือ", "en": "North Macedonia", "capital": "สโกเปีย", "flag": "🇲🇰", "lat": 41.9981, "lng": 21.4254, "tz": 1.0},
    {"th": "โอมาน", "en": "Oman", "capital": "มัสกัต", "flag": "🇴🇲", "lat": 23.5880, "lng": 58.3829, "tz": 4.0},
    {"th": "ปากีสถาน", "en": "Pakistan", "capital": "อิสลามาบัด", "flag": "🇵🇰", "lat": 33.6844, "lng": 73.0479, "tz": 5.0},
    {"th": "ปาเลา", "en": "Palau", "capital": "เงรุลมุด", "flag": "🇵🇼", "lat": 7.5006, "lng": 134.6242, "tz": 9.0},
    {"th": "ปาเลสไตน์", "en": "Palestine", "capital": "รามัลเลาะห์", "flag": "🇵🇸", "lat": 31.9038, "lng": 35.2034, "tz": 2.0},
    {"th": "ปานามา", "en": "Panama", "capital": "ปานามาซิตี", "flag": "🇵🇦", "lat": 8.9824, "lng": -79.5199, "tz": -5.0},
    {"th": "ปาปัวนิวกินี", "en": "Papua New Guinea", "capital": "พอร์ตมอร์สบี", "flag": "🇵🇬", "lat": -9.4438, "lng": 147.1803, "tz": 10.0},
    {"th": "ปารากวัย", "en": "Paraguay", "capital": "อาซุนซีออน", "flag": "🇵🇾", "lat": -25.2637, "lng": -57.5759, "tz": -4.0},
    {"th": "เปรู", "en": "Peru", "capital": "ลิมา", "flag": "🇵🇪", "lat": -12.0464, "lng": -77.0428, "tz": -5.0},
    {"th": "ฟิลิปปินส์", "en": "Philippines", "capital": "มะนิลา", "flag": "🇵🇭", "lat": 14.5995, "lng": 120.9842, "tz": 8.0, "aliases": ["มะนิลา", "manila"]},
    {"th": "โปแลนด์", "en": "Poland", "capital": "วอร์ซอ", "flag": "🇵🇱", "lat": 52.2297, "lng": 21.0122, "tz": 1.0, "aliases": ["วอร์ซอ", "warsaw"]},
    {"th": "โปรตุเกส", "en": "Portugal", "capital": "ลิสบอน", "flag": "🇵🇹", "lat": 38.7223, "lng": -9.1393, "tz": 0.0, "aliases": ["ลิสบอน", "lisbon"]},
    {"th": "กาตาร์", "en": "Qatar", "capital": "โดฮา", "flag": "🇶🇦", "lat": 25.2854, "lng": 51.5310, "tz": 3.0, "aliases": ["โดฮา", "doha"]},
    {"th": "โรมาเนีย", "en": "Romania", "capital": "บูคาเรสต์", "flag": "🇷🇴", "lat": 44.4268, "lng": 26.1025, "tz": 2.0},
    {"th": "รัสเซีย", "en": "Russia", "capital": "มอสโก", "flag": "🇷🇺", "lat": 55.7558, "lng": 37.6173, "tz": 3.0, "aliases": ["มอสโก", "moscow"]},
    {"th": "รวันดา", "en": "Rwanda", "capital": "คิกาลี", "flag": "🇷🇼", "lat": -1.9441, "lng": 30.0619, "tz": 2.0},
    {"th": "เซนต์คิตส์และเนวิส", "en": "Saint Kitts and Nevis", "capital": "บาสแตร์", "flag": "🇰🇳", "lat": 17.3026, "lng": -62.7177, "tz": -4.0},
    {"th": "เซนต์ลูเชีย", "en": "Saint Lucia", "capital": "แคสตรีส์", "flag": "🇱🇨", "lat": 14.0101, "lng": -60.9875, "tz": -4.0},
    {"th": "เซนต์วินเซนต์และเกรนาดีนส์", "en": "Saint Vincent and the Grenadines", "capital": "คิงส์ทาวน์", "flag": "🇻🇨", "lat": 13.1587, "lng": -61.2248, "tz": -4.0},
    {"th": "ซามัว", "en": "Samoa", "capital": "อาปีอา", "flag": "🇼🇸", "lat": -13.8333, "lng": -171.7667, "tz": 13.0},
    {"th": "ซานมารีโน", "en": "San Marino", "capital": "ซานมารีโน", "flag": "🇸🇲", "lat": 43.9356, "lng": 12.4473, "tz": 1.0},
    {"th": "เซาตูเมและปรินซีปี", "en": "Sao Tome and Principe", "capital": "เซาตูเม", "flag": "🇸🇹", "lat": 0.3365, "lng": 6.7273, "tz": 0.0},
    {"th": "ซาอุดีอาระเบีย", "en": "Saudi Arabia", "capital": "ริยาด", "flag": "🇸🇦", "lat": 24.7136, "lng": 46.6753, "tz": 3.0, "aliases": ["ซาอุ", "ริยาด", "riyadh"]},
    {"th": "เซเนกัล", "en": "Senegal", "capital": "ดาการ์", "flag": "🇸🇳", "lat": 14.7167, "lng": -17.4677, "tz": 0.0},
    {"th": "เซอร์เบีย", "en": "Serbia", "capital": "เบลเกรด", "flag": "🇷🇸", "lat": 44.7866, "lng": 20.4489, "tz": 1.0},
    {"th": "เซเชลส์", "en": "Seychelles", "capital": "วิกตอเรีย", "flag": "🇸🇨", "lat": -4.6191, "lng": 55.4513, "tz": 4.0},
    {"th": "เซียร์ราลีโอน", "en": "Sierra Leone", "capital": "ฟรีทาวน์", "flag": "🇸🇱", "lat": 8.4657, "lng": -13.2317, "tz": 0.0},
    {"th": "สโลวาเกีย", "en": "Slovakia", "capital": "บราติสลาวา", "flag": "🇸🇰", "lat": 48.1486, "lng": 17.1077, "tz": 1.0},
    {"th": "สโลวีเนีย", "en": "Slovenia", "capital": "ลูบลิยานา", "flag": "🇸🇮", "lat": 46.0569, "lng": 14.5058, "tz": 1.0},
    {"th": "หมู่เกาะโซโลมอน", "en": "Solomon Islands", "capital": "โฮนีอารา", "flag": "🇸🇧", "lat": -9.4456, "lng": 159.9729, "tz": 11.0},
    {"th": "โซมาเลีย", "en": "Somalia", "capital": "โมกาดิชู", "flag": "🇸🇴", "lat": 2.0469, "lng": 45.3182, "tz": 3.0},
    {"th": "แอฟริกาใต้", "en": "South Africa", "capital": "พริทอเรีย / เคปทาวน์", "flag": "🇿🇦", "lat": -25.7479, "lng": 28.2293, "tz": 2.0},
    {"th": "ซูดานใต้", "en": "South Sudan", "capital": "จูบา", "flag": "🇸🇸", "lat": 4.8594, "lng": 31.5713, "tz": 2.0},
    {"th": "สเปน", "en": "Spain", "capital": "มาดริด", "flag": "🇪🇸", "lat": 40.4168, "lng": -3.7038, "tz": 1.0, "aliases": ["มาดริด", "บาร์เซโลนา", "madrid", "barcelona"]},
    {"th": "ศรีลังกา", "en": "Sri Lanka", "capital": "โคลัมโบ", "flag": "🇱🇰", "lat": 6.9271, "lng": 79.8612, "tz": 5.5},
    {"th": "ซูดาน", "en": "Sudan", "capital": "คาร์ทูม", "flag": "🇸🇩", "lat": 15.5007, "lng": 32.5599, "tz": 2.0},
    {"th": "ซูรินาม", "en": "Suriname", "capital": "ปารามาริโบ", "flag": "🇸🇷", "lat": 5.8520, "lng": -55.2038, "tz": -3.0},
    {"th": "ซีเรีย", "en": "Syria", "capital": "ดามัสกัส", "flag": "🇸🇾", "lat": 33.5138, "lng": 36.2765, "tz": 3.0},
    {"th": "ทาจิกิสถาน", "en": "Tajikistan", "capital": "ดูชานเบ", "flag": "🇹🇯", "lat": 38.5598, "lng": 68.7870, "tz": 5.0},
    {"th": "แทนซาเนีย", "en": "Tanzania", "capital": "โดโดมา", "flag": "🇹🇿", "lat": -6.1630, "lng": 35.7516, "tz": 3.0},
    {"th": "ติมอร์-เลสเต", "en": "Timor-Leste", "capital": "ดิลี", "flag": "🇹🇱", "lat": -8.5569, "lng": 125.5603, "tz": 9.0, "aliases": ["ติมอร์", "east timor"]},
    {"th": "โตโก", "en": "Togo", "capital": "โลเม", "flag": "🇹🇬", "lat": 6.1725, "lng": 1.2314, "tz": 0.0},
    {"th": "ตองงา", "en": "Tonga", "capital": "นูกูอาโลฟา", "flag": "🇹🇴", "lat": -21.1393, "lng": -175.2049, "tz": 13.0},
    {"th": "ตรินิแดดและโตเบโก", "en": "Trinidad and Tobago", "capital": "พอร์ตออฟสเปน", "flag": "🇹🇹", "lat": 10.6918, "lng": -61.2225, "tz": -4.0},
    {"th": "ตูนิเซีย", "en": "Tunisia", "capital": "ตูนิส", "flag": "🇹🇳", "lat": 36.8065, "lng": 10.1815, "tz": 1.0},
    {"th": "ตุรกี", "en": "Turkey", "capital": "อังการา / อิสตันบูล", "flag": "🇹🇷", "lat": 41.0082, "lng": 28.9784, "tz": 3.0, "aliases": ["ทูร์เคีย", "turkiye", "อิสตันบูล", "istanbul"]},
    {"th": "เติร์กเมนิสถาน", "en": "Turkmenistan", "capital": "อาชกาบัต", "flag": "🇹🇲", "lat": 37.9601, "lng": 58.3261, "tz": 5.0},
    {"th": "ตูวาลู", "en": "Tuvalu", "capital": "ฟูนาฟูตี", "flag": "🇹🇻", "lat": -8.5211, "lng": 179.1962, "tz": 12.0},
    {"th": "ยูกันดา", "en": "Uganda", "capital": "กัมปาลา", "flag": "🇺🇬", "lat": 0.3476, "lng": 32.5825, "tz": 3.0},
    {"th": "ยูเครน", "en": "Ukraine", "capital": "เคียฟ", "flag": "🇺🇦", "lat": 50.4501, "lng": 30.5234, "tz": 2.0},
    {"th": "อุรุกวัย", "en": "Uruguay", "capital": "มอนเตวิเดโอ", "flag": "🇺🇾", "lat": -34.9011, "lng": -56.1645, "tz": -3.0},
    {"th": "อุซเบกิสถาน", "en": "Uzbekistan", "capital": "ทาชเคนต์", "flag": "🇺🇿", "lat": 41.2995, "lng": 69.2401, "tz": 5.0},
    {"th": "วานูอาตู", "en": "Vanuatu", "capital": "พอร์ตวิลา", "flag": "🇻🇺", "lat": -17.7333, "lng": 168.3273, "tz": 11.0},
    {"th": "นครรัฐวาติกัน", "en": "Vatican City", "capital": "วาติกัน", "flag": "🇻🇦", "lat": 41.9029, "lng": 12.4534, "tz": 1.0, "aliases": ["วาติกัน"]},
    {"th": "เวเนซุเอลา", "en": "Venezuela", "capital": "การากัส", "flag": "🇻🇪", "lat": 10.4806, "lng": -66.9036, "tz": -4.0},
    {"th": "เยเมน", "en": "Yemen", "capital": "ซานา", "flag": "🇾🇪", "lat": 15.3694, "lng": 44.1910, "tz": 3.0},
    {"th": "แซมเบีย", "en": "Zambia", "capital": "ลูซากา", "flag": "🇿🇲", "lat": -15.3875, "lng": 28.3228, "tz": 2.0},
    {"th": "ซิมบับเว", "en": "Zimbabwe", "capital": "ฮาราเร", "flag": "🇿🇼", "lat": -17.8252, "lng": 31.0335, "tz": 2.0},
]

# Fast lookup dictionaries
COUNTRIES_BY_TH = {c["th"]: c for c in WORLD_COUNTRIES}
COUNTRIES_BY_EN = {c["en"].lower(): c for c in WORLD_COUNTRIES}


def format_tz_label(tz_offset: float) -> str:
    """Format numeric UTC offset (e.g., 9.0 -> 'UTC+9', -5.0 -> 'UTC-5', 5.5 -> 'UTC+5:30')."""
    try:
        tz = float(tz_offset)
    except (TypeError, ValueError):
        tz = 7.0
    sign = "+" if tz >= 0 else "-"
    abs_tz = abs(tz)
    hrs = int(abs_tz)
    mins = int(round((abs_tz - hrs) * 60))
    if mins > 0:
        return f"UTC{sign}{hrs}:{mins:02d}"
    return f"UTC{sign}{hrs}"


def resolve_country(query: str):
    """
    Resolve a country name (Thai, English, or common alias) to its country dictionary.
    Returns the country dict or None if not matched.
    """
    if not query or not isinstance(query, str):
        return None
    q = query.strip()
    if not q:
        return None
    q_low = q.lower()

    # 1. Exact Thai or English match
    if q in COUNTRIES_BY_TH:
        return COUNTRIES_BY_TH[q]
    if q_low in COUNTRIES_BY_EN:
        return COUNTRIES_BY_EN[q_low]

    # 2. Exact alias match
    for c in WORLD_COUNTRIES:
        for al in c.get("aliases", []):
            if q_low == al.lower():
                return c

    # 3. Strip leading "ประเทศ" or "อยู่" prefix if present
    cleaned = q
    for prefix in ("ประเทศ", "อยู่ต่างประเทศ", "ต่างประเทศ", "อยู่"):
        if cleaned.startswith(prefix):
            cleaned = cleaned[len(prefix):].strip()
    if cleaned and cleaned != q:
        if cleaned in COUNTRIES_BY_TH:
            return COUNTRIES_BY_TH[cleaned]
        c_low = cleaned.lower()
        if c_low in COUNTRIES_BY_EN:
            return COUNTRIES_BY_EN[c_low]
        for c in WORLD_COUNTRIES:
            for al in c.get("aliases", []):
                if c_low == al.lower():
                    return c

    # 4. Substring match (longest match first to prevent partial collisions)
    candidates = sorted(WORLD_COUNTRIES, key=lambda x: -len(x["th"]))
    for c in candidates:
        if c["th"] in q or (len(q) >= 3 and q in c["th"]):
            return c
    for c in sorted(WORLD_COUNTRIES, key=lambda x: -len(x["en"])):
        en_low = c["en"].lower()
        if en_low in q_low or (len(q_low) >= 4 and q_low in en_low):
            return c
    for c in WORLD_COUNTRIES:
        for al in c.get("aliases", []):
            al_low = al.lower()
            if len(al_low) >= 3 and (al_low in q_low or (len(q_low) >= 3 and q_low in al_low)):
                return c

    return None
