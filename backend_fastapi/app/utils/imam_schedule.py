"""
Imam schedule and prayer information utility
Fetches information about which imam will lead prayers at Masjid al-Haram and Masjid an-Nabawi
"""
import httpx
from datetime import datetime, timezone
from typing import Dict, Optional
import re

# Official sources
HARAMAIN_WEBSITE = "https://alharamain.gov.sa"
HARAMAIN_TV_SCHEDULE = "https://haramain.tv/weekly-schedules/"

# Common imams at Masjid al-Haram (Makkah)
MAKKAH_IMAMS = [
    "Sheikh Abdul Rahman Al-Sudais",
    "Sheikh Saud Al-Shuraim",
    "Sheikh Maher Al-Muaiqly",
    "Sheikh Bandar Baleelah",
    "Sheikh Yasser Al-Dosari",
    "Sheikh Faisal Ghazzawi",
    "Sheikh Khalid Al-Ghamdi",
    "Sheikh Salih Al-Talib"
]

# Common imams at Masjid an-Nabawi (Madinah)
MADINAH_IMAMS = [
    "Sheikh Ali Al-Hudhaifi",
    "Sheikh Abdul Bari Al-Thubaiti",
    "Sheikh Hussain Al-Sheikh",
    "Sheikh Salih Al-Maghamsi",
    "Sheikh Ahmed Al-Hudhaifi",
    "Sheikh Abdullah Al-Bu'ayjan"
]


def get_current_prayer_time() -> str:
    """Get current prayer time based on time of day"""
    now = datetime.now(timezone.utc)
    hour = now.hour
    
    # Convert to Mecca time (UTC+3)
    mecca_hour = (hour + 3) % 24
    
    if 4 <= mecca_hour < 6:
        return "Fajr"
    elif 12 <= mecca_hour < 14:
        return "Dhuhr"
    elif 15 <= mecca_hour < 17:
        return "Asr"
    elif 18 <= mecca_hour < 20:
        return "Maghrib"
    elif 20 <= mecca_hour < 24 or 0 <= mecca_hour < 4:
        return "Isha"
    else:
        return "Fajr"  # Default


def fetch_imam_schedule_from_web(mosque: str = "makkah") -> Optional[Dict]:
    """
    Fetch imam schedule from Haramain website
    Note: This is a placeholder - actual implementation would require
    web scraping or API access to official sources
    """
    try:
        # In production, this would scrape or use API from:
        # - https://alharamain.gov.sa
        # - https://haramain.tv/weekly-schedules/
        
        # For now, return a structured response that can be updated
        # with real data when API access is available
        return None
    except Exception as e:
        print(f"Error fetching imam schedule: {e}")
        return None


def get_imam_info(mosque: str = "makkah", prayer: Optional[str] = None, language: str = "en") -> str:
    """
    Get information about which imam will lead prayer
    Args:
        mosque: "makkah" or "madinah"
        prayer: "Fajr", "Dhuhr", "Asr", "Maghrib", "Isha" (optional, auto-detects)
        language: "en", "bn", "ar", "ur"
    """
    # Try to fetch from web first
    schedule = fetch_imam_schedule_from_web(mosque)
    
    # If web fetch fails, provide helpful information
    if not schedule:
        # Determine current prayer if not specified
        if not prayer:
            prayer = get_current_prayer_time()
        
        # Get mosque name in requested language
        if mosque.lower() in ["makkah", "macca", "mecca", "haram"]:
            mosque_name_ar = "المسجد الحرام"
            mosque_name_en = "Masjid al-Haram (Makkah)"
            mosque_name_bn = "মসজিদুল হারাম (মক্কা)"
            mosque_name_ur = "مسجد الحرام (مکہ)"
            imams_list = MAKKAH_IMAMS
        else:
            mosque_name_ar = "المسجد النبوي"
            mosque_name_en = "Masjid an-Nabawi (Madinah)"
            mosque_name_bn = "মসজিদে নববী (মদিনা)"
            mosque_name_ur = "مسجد نبوی (مدینہ)"
            imams_list = MADINAH_IMAMS
        
        # Prayer names in different languages
        prayer_names = {
            "Fajr": {"en": "Fajr", "ar": "الفجر", "bn": "ফজর", "ur": "فجر"},
            "Dhuhr": {"en": "Dhuhr", "ar": "الظهر", "bn": "যোহর", "ur": "ظہر"},
            "Asr": {"en": "Asr", "ar": "العصر", "bn": "আসর", "ur": "عصر"},
            "Maghrib": {"en": "Maghrib", "ar": "المغرب", "bn": "মাগরিব", "ur": "মাগরিব"},
            "Isha": {"en": "Isha", "ar": "العشاء", "bn": "ইশা", "ur": "عشاء"}
        }
        
        prayer_name = prayer_names.get(prayer, {}).get(language, prayer)
        
        if language == "en":
            return f"For {prayer_name} prayer at {mosque_name_en}, please check the official Haramain website or app for the current imam schedule.\n\n" \
                   f"📱 Official Sources:\n" \
                   f"• Website: https://alharamain.gov.sa\n" \
                   f"• Haramain TV: https://haramain.tv/weekly-schedules/\n\n" \
                   f"Common imams at {mosque_name_en} include:\n" \
                   f"• {', '.join(imams_list[:3])}\n" \
                   f"• And others\n\n" \
                   f"💡 Tip: Imam schedules are updated weekly. Check the official sources for the most current information."
        
        elif language == "bn":
            return f"{mosque_name_bn} এ {prayer_name} নামাজের জন্য, দয়া করে বর্তমান ইমামের সময়সূচী জানতে অফিসিয়াল হারামাইন ওয়েবসাইট বা অ্যাপ চেক করুন।\n\n" \
                   f"📱 অফিসিয়াল সূত্র:\n" \
                   f"• ওয়েবসাইট: https://alharamain.gov.sa\n" \
                   f"• হারামাইন টিভি: https://haramain.tv/weekly-schedules/\n\n" \
                   f"{mosque_name_bn} এর সাধারণ ইমামগণ:\n" \
                   f"• {', '.join(imams_list[:3])}\n" \
                   f"• এবং অন্যান্য\n\n" \
                   f"💡 টিপ: ইমামের সময়সূচী সাপ্তাহিক আপডেট হয়। সর্বশেষ তথ্যের জন্য অফিসিয়াল সূত্র চেক করুন।"
        
        elif language == "ar":
            return f"لصلاة {prayer_name} في {mosque_name_ar}، يرجى التحقق من موقع أو تطبيق الحرمين الرسمي للحصول على جدول الإمام الحالي.\n\n" \
                   f"📱 المصادر الرسمية:\n" \
                   f"• الموقع: https://alharamain.gov.sa\n" \
                   f"• قناة الحرمين: https://haramain.tv/weekly-schedules/\n\n" \
                   f"الأئمة الشائعون في {mosque_name_ar}:\n" \
                   f"• {', '.join(imams_list[:3])}\n" \
                   f"• وغيرهم\n\n" \
                   f"💡 نصيحة: يتم تحديث جداول الأئمة أسبوعياً. تحقق من المصادر الرسمية للحصول على أحدث المعلومات."
        
        elif language == "ur":
            return f"{mosque_name_ur} میں {prayer_name} نماز کے لیے، براہ کرم موجودہ امام کا شیڈول جاننے کے لیے سرکاری حریمین ویب سائٹ یا ایپ چیک کریں۔\n\n" \
                   f"📱 سرکاری ذرائع:\n" \
                   f"• ویب سائٹ: https://alharamain.gov.sa\n" \
                   f"• حریمین ٹی وی: https://haramain.tv/weekly-schedules/\n\n" \
                   f"{mosque_name_ur} کے عام ائمہ:\n" \
                   f"• {', '.join(imams_list[:3])}\n" \
                   f"• اور دوسرے\n\n" \
                   f"💡 ٹپ: امام کا شیڈول ہفتہ وار اپڈیٹ ہوتا ہے۔ تازہ ترین معلومات کے لیے سرکاری ذرائع چیک کریں۔"
    
    # If we had real schedule data, return it here
    return ""


def extract_mosque_from_message(message: str) -> str:
    """Extract mosque name from message"""
    message_lower = message.lower()
    
    if any(word in message_lower for word in ["madinah", "madinah", "nabawi", "nabawi", "مدينة", "مدینہ", "نبوی"]):
        return "madinah"
    else:
        return "makkah"  # Default to Makkah


def extract_prayer_from_message(message: str) -> Optional[str]:
    """Extract prayer name from message"""
    message_lower = message.lower()
    
    prayer_keywords = {
        "fajr": ["fajr", "ফজর", "الفجر", "فجر", "ফজর"],
        "dhuhr": ["dhuhr", "zuhr", "যোহর", "الظهر", "ظہر", "যোহর"],
        "asr": ["asr", "আসর", "العصر", "عصر", "আসর"],
        "maghrib": ["maghrib", "মাগরিব", "المغرب", "مغرب", "মাগরিব"],
        "isha": ["isha", "isha", "ইশা", "العشاء", "عشاء", "ইশা"]
    }
    
    for prayer, keywords in prayer_keywords.items():
        if any(keyword in message_lower for keyword in keywords):
            return prayer.capitalize()
    
    return None

