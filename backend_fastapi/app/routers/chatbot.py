"""
Chatbot router with language detection and intent classification
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional
import re

from app.database import get_db
from app.models.crowd_zone import CrowdZone
from app.utils.language_detect import detect_language
from app.utils.intent_classifier import classify_intent, get_response
from app.utils.imam_schedule import get_imam_info, extract_mosque_from_message, extract_prayer_from_message
from app.utils.umrah_package_search import (
    search_umrah_packages,
    search_umrah_packages_async,
    format_umrah_package_response, 
    extract_month_from_message, 
    extract_country_from_message
)
from app.utils.umrah_guide import get_umrah_guide, get_ihram_guide, calculate_umrah_budget

router = APIRouter()


class ChatMessage(BaseModel):
    message: str
    language: Optional[str] = None  # If not provided, will be auto-detected
    pilgrim_id: Optional[str] = None


class ChatResponse(BaseModel):
    response: str
    detected_language: str
    intent: str


def get_crowd_status_for_area(area_name: str, db: Session, language: str = "en") -> str:
    """Get crowd status for a specific area"""
    # Normalize area name
    area_lower = area_name.lower()
    
    # Map common area names to zone names
    area_mapping = {
        "tawaf": "Tawaf",
        "haramain": "Tawaf",
        "haram": "Tawaf",
        "kaaba": "Tawaf",
        "jamarat": "Jamarat",
        "safa": "Safa_Marwa",
        "marwa": "Safa_Marwa",
        "safa marwa": "Safa_Marwa",
        "arafat": "Arafat"
    }
    
    zone_name = None
    for key, value in area_mapping.items():
        if key in area_lower:
            zone_name = value
            break
    
    if not zone_name:
        # Try to find by exact match
        zone_name = area_name.capitalize()
    
    # Get latest crowd alert for this zone (try multiple matching strategies)
    alert = None
    
    # First try exact match
    if zone_name:
        alert = db.query(CrowdZone).filter(
            CrowdZone.zone_name == zone_name
        ).order_by(CrowdZone.timestamp.desc()).first()
    
    # If not found, try case-insensitive match
    if not alert and zone_name:
        alert = db.query(CrowdZone).filter(
            CrowdZone.zone_name.ilike(f"%{zone_name}%")
        ).order_by(CrowdZone.timestamp.desc()).first()
    
    # If still not found, try matching with area name directly
    if not alert:
        alert = db.query(CrowdZone).filter(
            CrowdZone.zone_name.ilike(f"%{area_name}%")
        ).order_by(CrowdZone.timestamp.desc()).first()
    
    # If still not found, get the most recent alert for any zone
    if not alert:
        alert = db.query(CrowdZone).order_by(CrowdZone.timestamp.desc()).first()
    
    if alert:
        density = alert.density_score
        if language == "en":
            if density > 0.7:
                return f"⚠️ Warning: {zone_name} area is currently very crowded (density: {density:.0%}). Please wait or come back later."
            elif density > 0.5:
                return f"⚠️ Caution: {zone_name} area is moderately crowded (density: {density:.0%}). You may experience some delays."
            else:
                return f"✅ Good news: {zone_name} area is not very crowded right now (density: {density:.0%}). It's a good time to visit."
        elif language == "bn":
            if density > 0.7:
                return f"⚠️ সতর্কতা: {zone_name} এলাকায় বর্তমানে খুবই ভিড় (ঘনত্ব: {density:.0%})। দয়া করে অপেক্ষা করুন বা পরে আসুন।"
            elif density > 0.5:
                return f"⚠️ সতর্কতা: {zone_name} এলাকায় বর্তমানে মাঝারি ভিড় (ঘনত্ব: {density:.0%})। কিছু বিলম্ব হতে পারে।"
            else:
                return f"✅ ভালো খবর: {zone_name} এলাকায় এখন তেমন ভিড় নেই (ঘনত্ব: {density:.0%})। এখন যাওয়ার ভালো সময়।"
        elif language == "ar":
            if density > 0.7:
                return f"⚠️ تحذير: منطقة {zone_name} مزدحمة جداً الآن (الكثافة: {density:.0%}). يرجى الانتظار أو العودة لاحقاً."
            elif density > 0.5:
                return f"⚠️ حذر: منطقة {zone_name} مزدحمة بشكل معتدل الآن (الكثافة: {density:.0%}). قد تواجه بعض التأخير."
            else:
                return f"✅ أخبار جيدة: منطقة {zone_name} ليست مزدحمة جداً الآن (الكثافة: {density:.0%}). الوقت مناسب للزيارة."
        elif language == "ur":
            if density > 0.7:
                return f"⚠️ انتباہ: {zone_name} علاقہ فی الوقت بہت زیادہ بھیڑ ہے (کثافت: {density:.0%})۔ براہ کرم انتظار کریں یا بعد میں آئیں۔"
            elif density > 0.5:
                return f"⚠️ احتیاط: {zone_name} علاقہ فی الوقت درمیانی بھیڑ ہے (کثافت: {density:.0%})۔ کچھ تاخیر ہو سکتی ہے۔"
            else:
                return f"✅ اچھی خبر: {zone_name} علاقہ فی الوقت زیادہ بھیڑ نہیں ہے (کثافت: {density:.0%})۔ یہ جانے کا اچھا وقت ہے۔"
    
    # No data available
    if language == "en":
        return f"I don't have real-time crowd data for {area_name} right now. Generally, Tawaf area can be busy during prayer times. It's best to check the crowd alerts section in the app."
    elif language == "bn":
        return f"{area_name} এলাকার জন্য আমার কাছে এখন রিয়েল-টাইম ভিড়ের তথ্য নেই। সাধারণত, নামাজের সময় তাওয়াফ এলাকায় ভিড় হতে পারে। অ্যাপের ভিড় সতর্কতা বিভাগে দেখুন।"
    elif language == "ar":
        return f"ليس لدي بيانات ازدحام في الوقت الفعلي لمنطقة {area_name} الآن. بشكل عام، منطقة الطواف قد تكون مزدحمة أثناء أوقات الصلاة. من الأفضل التحقق من قسم تنبيهات الازدحام في التطبيق."
    elif language == "ur":
        return f"میرے پاس {area_name} علاقے کے لیے فی الوقت رئیل ٹائم بھیڑ کا ڈیٹا نہیں ہے۔ عام طور پر، نماز کے اوقات میں طواف کا علاقہ مصروف ہو سکتا ہے۔ ایپ کے بھیڑ کے انتباہات سیکشن میں چیک کریں۔"


def get_location_info(location_query: str, language: str = "en") -> str:
    """Get information about a specific location"""
    query_lower = location_query.lower()
    
    # Extract gate numbers or location names
    gate_match = re.search(r'gate\s*(\d+)', query_lower)
    gate_number = gate_match.group(1) if gate_match else None
    
    # Check for King Fahad gate
    if "king fahad" in query_lower or "king fahd" in query_lower or "fahad" in query_lower:
        if language == "en":
            return f"King Fahad Gate 27 is located on the northern side of the Grand Mosque (Masjid al-Haram). It's one of the main entrances. To find it:\n\n📍 Use the navigation feature in the app to get directions\n📍 Look for Gate 27 signs inside the mosque\n📍 It's near the King Fahad expansion area\n\nYou can use the 'Navigation' section in the app to get GPS directions to this gate."
        elif language == "bn":
            return f"কিং ফাহাদ গেট ২৭ মসজিদুল হারামের উত্তর দিকে অবস্থিত। এটি প্রধান প্রবেশপথগুলোর একটি। এটি খুঁজে পেতে:\n\n📍 অ্যাপের নেভিগেশন বৈশিষ্ট্য ব্যবহার করুন\n📍 মসজিদের ভিতরে গেট ২৭ এর সাইন দেখুন\n📍 এটি কিং ফাহাদ সম্প্রসারণ এলাকার কাছে\n\nআপনি অ্যাপের 'নেভিগেশন' বিভাগে GPS নির্দেশনা পেতে পারেন।"
        elif language == "ar":
            return f"بوابة الملك فهد 27 تقع على الجانب الشمالي من المسجد الحرام. إنها واحدة من المداخل الرئيسية. للعثور عليها:\n\n📍 استخدم ميزة التنقل في التطبيق للحصول على الاتجاهات\n📍 ابحث عن لافتات البوابة 27 داخل المسجد\n📍 إنها قريبة من منطقة توسعة الملك فهد\n\nيمكنك استخدام قسم 'التنقل' في التطبيق للحصول على اتجاهات GPS لهذه البوابة."
        elif language == "ur":
            return f"کنگ فہد گیٹ 27 مسجد الحرام کے شمالی طرف واقع ہے۔ یہ اہم داخلی راستوں میں سے ایک ہے۔ اسے تلاش کرنے کے لیے:\n\n📍 ایپ میں نیویگیشن فیچر استعمال کریں\n📍 مسجد کے اندر گیٹ 27 کے نشانات دیکھیں\n📍 یہ کنگ فہد توسیع کے علاقے کے قریب ہے\n\nآپ ایپ کے 'نیویگیشن' سیکشن میں GPS ہدایات حاصل کر سکتے ہیں۔"
    
    # Generic location response
    if language == "en":
        return f"For location information about '{location_query}', please use the Navigation feature in the app. It will provide you with GPS directions and a map. You can also ask about specific gates, tents, or hotels, and I'll help you find them."
    elif language == "bn":
        return f"'{location_query}' সম্পর্কে অবস্থান তথ্যের জন্য, দয়া করে অ্যাপের নেভিগেশন বৈশিষ্ট্য ব্যবহার করুন। এটি আপনাকে GPS নির্দেশনা এবং মানচিত্র দেবে। আপনি নির্দিষ্ট গেট, তাবু বা হোটেল সম্পর্কেও জিজ্ঞাসা করতে পারেন।"
    elif language == "ar":
        return f"لمعلومات الموقع حول '{location_query}'، يرجى استخدام ميزة التنقل في التطبيق. سيوفر لك اتجاهات GPS وخريطة. يمكنك أيضاً السؤال عن بوابات أو خيام أو فنادق محددة."
    elif language == "ur":
        return f"'{location_query}' کے بارے میں مقام کی معلومات کے لیے، براہ کرم ایپ میں نیویگیشن فیچر استعمال کریں۔ یہ آپ کو GPS ہدایات اور نقشہ فراہم کرے گا۔ آپ مخصوص گیٹس، خیموں یا ہوٹلوں کے بارے میں بھی پوچھ سکتے ہیں۔"


@router.post("/message", response_model=ChatResponse)
async def process_message(
    chat_message: ChatMessage,
    db: Session = Depends(get_db)
):
    """Process chatbot message with language detection and intent classification"""
    # Detect language if not provided
    if not chat_message.language:
        detected_lang = detect_language(chat_message.message)
    else:
        detected_lang = chat_message.language
    
    # Classify intent
    intent = classify_intent(chat_message.message, detected_lang)
    
    # Get response based on intent
    if intent == "umrah_price":
        # Extract month and country from message
        month = extract_month_from_message(chat_message.message)
        country = extract_country_from_message(chat_message.message)
        
        # Extract duration (default 7 days)
        message_lower = chat_message.message.lower()
        duration_match = re.search(r'(\d+)\s*(day|days|দিন|রাত)', message_lower)
        duration_days = int(duration_match.group(1)) if duration_match else 7
        
        # Extract hotel category (default 4_star)
        hotel_category = "4_star"
        if any(word in message_lower for word in ["5 star", "five star", "luxury", "লাক্সারি"]):
            hotel_category = "5_star_walking"
        elif any(word in message_lower for word in ["3 star", "three star", "budget", "সাশ্রয়ী"]):
            hotel_category = "3_star"
        
        # Get comprehensive Umrah package information with LIVE data
        try:
            # Use async version for live data (since we're in async function)
            package_data = await search_umrah_packages_async(
                country=country,
                month=month,
                duration_days=duration_days,
                hotel_category=hotel_category
            )
        except Exception as e:
            print(f"Error fetching live data: {e}")
            # Fallback to synchronous version
            package_data = search_umrah_packages(
                country=country,
                month=month,
                duration_days=duration_days,
                hotel_category=hotel_category
            )
        
        # Format response in user's language
        response = format_umrah_package_response(package_data, detected_lang)
    elif intent == "umrah_guide":
        # Check if asking specifically about ihram
        message_lower = chat_message.message.lower()
        if any(keyword in message_lower for keyword in ["ihram", "ইহরাম", "إحرام", "احرام", "ihram porar", "ihram kivabe"]):
            response = get_ihram_guide(language=detected_lang)
        else:
            # Complete Umrah guide (without videos, with animation link)
            response = get_umrah_guide(language=detected_lang, include_videos=False)
    elif intent == "budget_calculator":
        # Extract price from message if mentioned
        message_lower = chat_message.message.lower()
        price_match = re.search(r'(\d+[,\d]*)\s*(dollar|usd|\$|টাকা|রুপি)', message_lower)
        package_price = float(price_match.group(1).replace(',', '')) if price_match else 1600  # Default
        
        # Calculate budget
        response = calculate_umrah_budget(package_price=package_price, additional_expenses=500, language=detected_lang)
    elif intent == "prayer_imam":
        # Extract mosque and prayer from message
        mosque = extract_mosque_from_message(chat_message.message)
        prayer = extract_prayer_from_message(chat_message.message)
        
        # Get imam information
        response = get_imam_info(mosque=mosque, prayer=prayer, language=detected_lang)
    elif intent == "crowd_status":
        # Extract area name from message (support multiple languages)
        message_lower = chat_message.message.lower()
        
        # English keywords
        area_keywords_en = ["tawaf", "haramain", "haram", "kaaba", "jamarat", "safa", "marwa", "arafat"]
        # Bangla keywords
        area_keywords_bn = ["তাওয়াফ", "তাওয়াফ", "হরমাইন", "হারাম", "কাবা", "জামারাত", "সাফা", "মারওয়া", "আরাফাত", "এরিয়া", "এলাকা"]
        # Banglish (Romanized Bangla) keywords
        area_keywords_banglish = ["tawaf", "area", "ekhon", "naki", "oi", "oi area"]
        # Arabic keywords
        area_keywords_ar = ["طواف", "حرم", "كعبة", "جمارات", "صفا", "مروة", "عرفات"]
        # Urdu keywords
        area_keywords_ur = ["طواف", "حرم", "کعبہ", "جمارات", "صفا", "مروہ", "عرفات"]
        
        # Combine all keywords
        all_keywords = area_keywords_en + area_keywords_bn + area_keywords_banglish + area_keywords_ar + area_keywords_ur
        
        area_name = None
        for keyword in all_keywords:
            if keyword in message_lower:
                # Map to English zone name
                if keyword in ["তাওয়াফ", "তাওয়াফ", "طواف", "طواف"] or keyword == "tawaf":
                    area_name = "tawaf"
                elif keyword in ["হরমাইন", "হারাম", "حرم", "حرم"] or keyword in ["haramain", "haram"]:
                    area_name = "tawaf"
                elif keyword in ["কাবা", "كعبة", "کعبہ"] or keyword == "kaaba":
                    area_name = "tawaf"
                elif keyword in ["জামারাত", "جمارات", "جمارات"] or keyword == "jamarat":
                    area_name = "jamarat"
                elif keyword in ["সাফা", "মারওয়া", "صفا", "مروة", "صفا", "مروہ"] or keyword in ["safa", "marwa"]:
                    area_name = "safa"
                elif keyword in ["আরাফাত", "عرفات", "عرفات"] or keyword == "arafat":
                    area_name = "arafat"
                elif keyword in ["এরিয়া", "এলাকা", "area"]:
                    # If just asking about "area", try to find zone name in context
                    # Check for zone names nearby in message (Bangla, Banglish, English)
                    if "তাওয়াফ" in message_lower or "তাওয়াফ" in message_lower or "tawaf" in message_lower:
                        area_name = "tawaf"
                    elif "জামারাত" in message_lower or "jamarat" in message_lower:
                        area_name = "jamarat"
                    elif "সাফা" in message_lower or "মারওয়া" in message_lower or "safa" in message_lower or "marwa" in message_lower:
                        area_name = "safa"
                    elif "tawaf" in message_lower:
                        area_name = "tawaf"
                    break
                elif keyword in ["ekhon", "naki", "oi"]:
                    # Banglish area indicators - check context
                    if "tawaf" in message_lower:
                        area_name = "tawaf"
                    elif "jamarat" in message_lower:
                        area_name = "jamarat"
                    elif "safa" in message_lower or "marwa" in message_lower:
                        area_name = "safa"
                    break
                else:
                    area_name = keyword
                break
        
        if area_name:
            response = get_crowd_status_for_area(area_name, db, detected_lang)
        else:
            # Generic crowd response
            response = get_response(intent, detected_lang)
            # Try to get any recent crowd data
            recent_alert = db.query(CrowdZone).order_by(CrowdZone.timestamp.desc()).first()
            if recent_alert:
                if detected_lang == "en":
                    response += f"\n\nLatest update: {recent_alert.zone_name} area has {recent_alert.density_score:.0%} crowd density."
                elif detected_lang == "bn":
                    response += f"\n\nসর্বশেষ আপডেট: {recent_alert.zone_name} এলাকায় {recent_alert.density_score:.0%} ভিড়ের ঘনত্ব রয়েছে।"
    elif intent == "find_location":
        response = get_location_info(chat_message.message, detected_lang)
    else:
        # Get standard response
        response = get_response(intent, detected_lang)
    
    return ChatResponse(
        response=response,
        detected_language=detected_lang,
        intent=intent
    )

