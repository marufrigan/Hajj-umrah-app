"""
Umrah package pricing and information utility
Searches for Umrah package prices and provides comprehensive information
"""
import requests
from datetime import datetime
from typing import Dict, Optional, List
import re

# Common Umrah package providers (for reference)
UMRAH_PROVIDERS = [
    "Saudi Airlines",
    "Emirates",
    "Qatar Airways",
    "Turkish Airlines",
    "Biman Bangladesh Airlines"
]

# Average price ranges (in USD) - will be updated with real data
AVERAGE_PRICES = {
    "september": {
        "economy": {"min": 1200, "max": 2000, "avg": 1600},
        "premium": {"min": 2500, "max": 4000, "avg": 3200},
        "luxury": {"min": 4000, "max": 8000, "avg": 6000}
    },
    "ramadan": {
        "economy": {"min": 1500, "max": 2500, "avg": 2000},
        "premium": {"min": 3000, "max": 5000, "avg": 4000},
        "luxury": {"min": 5000, "max": 10000, "avg": 7500}
    },
    "hajj": {
        "economy": {"min": 3000, "max": 5000, "avg": 4000},
        "premium": {"min": 6000, "max": 10000, "avg": 8000},
        "luxury": {"min": 10000, "max": 20000, "avg": 15000}
    }
}


def search_umrah_prices(month: str = "september", country: str = "bangladesh", language: str = "en") -> Dict:
    """
    Search for Umrah package prices
    Note: In production, this would integrate with:
    - Travel agency APIs
    - Airline booking systems
    - Web scraping from trusted sources
    - ChatGPT/LLM for price analysis
    """
    month_lower = month.lower()
    
    # Map month names
    month_map = {
        "september": "september",
        "sep": "september",
        "সেপ্টেম্বর": "september",
        "سبتمبر": "september",
        "ستمبر": "september"
    }
    
    # Get price data
    price_key = month_map.get(month_lower, "september")
    prices = AVERAGE_PRICES.get(price_key, AVERAGE_PRICES["september"])
    
    return {
        "month": month,
        "country": country,
        "prices": prices,
        "currency": "USD",
        "last_updated": datetime.now().isoformat(),
        "note": "Prices are approximate. Check with travel agencies for exact quotes."
    }


def get_umrah_price_info(month: str = "september", country: str = "bangladesh", language: str = "en") -> str:
    """
    Get formatted Umrah price information
    """
    price_data = search_umrah_prices(month, country, language)
    prices = price_data["prices"]
    
    if language == "en":
        return f"📊 Umrah Package Prices for {month.capitalize()} (from {country.capitalize()}):\n\n" \
               f"💰 Economy Package:\n" \
               f"   • Range: ${prices['economy']['min']} - ${prices['economy']['max']}\n" \
               f"   • Average: ${prices['economy']['avg']}\n\n" \
               f"💰 Premium Package:\n" \
               f"   • Range: ${prices['premium']['min']} - ${prices['premium']['max']}\n" \
               f"   • Average: ${prices['premium']['avg']}\n\n" \
               f"💰 Luxury Package:\n" \
               f"   • Range: ${prices['luxury']['min']} - ${prices['luxury']['max']}\n" \
               f"   • Average: ${prices['luxury']['avg']}\n\n" \
               f"💡 Tips:\n" \
               f"• Book early for better prices\n" \
               f"• Compare multiple travel agencies\n" \
               f"• Check airline websites directly\n" \
               f"• Consider group packages for discounts\n\n" \
               f"📱 Check these sources:\n" \
               f"• Saudi Airlines: https://www.saudia.com\n" \
               f"• Biman Bangladesh: https://www.biman-airlines.com\n" \
               f"• Local travel agencies in {country.capitalize()}\n\n" \
               f"⚠️ Note: Prices vary based on hotel quality, distance from Haram, and travel dates. " \
               f"Always verify with official sources."
    
    elif language == "bn":
        return f"📊 {month.capitalize()} মাসে উমরাহ প্যাকেজের দাম ({country.capitalize()} থেকে):\n\n" \
               f"💰 ইকোনমি প্যাকেজ:\n" \
               f"   • পরিসর: ${prices['economy']['min']} - ${prices['economy']['max']}\n" \
               f"   • গড়: ${prices['economy']['avg']}\n\n" \
               f"💰 প্রিমিয়াম প্যাকেজ:\n" \
               f"   • পরিসর: ${prices['premium']['min']} - ${prices['premium']['max']}\n" \
               f"   • গড়: ${prices['premium']['avg']}\n\n" \
               f"💰 লাক্সারি প্যাকেজ:\n" \
               f"   • পরিসর: ${prices['luxury']['min']} - ${prices['luxury']['max']}\n" \
               f"   • গড়: ${prices['luxury']['avg']}\n\n" \
               f"💡 পরামর্শ:\n" \
               f"• ভালো দামের জন্য আগে বুকিং করুন\n" \
               f"• একাধিক ট্রাভেল এজেন্সির দাম তুলনা করুন\n" \
               f"• সরাসরি এয়ারলাইন ওয়েবসাইট চেক করুন\n" \
               f"• ছাড়ের জন্য গ্রুপ প্যাকেজ বিবেচনা করুন\n\n" \
               f"📱 এই সূত্রগুলো চেক করুন:\n" \
               f"• সৌদি এয়ারলাইন্স: https://www.saudia.com\n" \
               f"• বিমান বাংলাদেশ: https://www.biman-airlines.com\n" \
               f"• {country.capitalize()} এর স্থানীয় ট্রাভেল এজেন্সি\n\n" \
               f"⚠️ নোট: দাম হোটেলের মান, হারাম থেকে দূরত্ব এবং ভ্রমণের তারিখের উপর নির্ভর করে পরিবর্তিত হয়। " \
               f"সর্বদা অফিসিয়াল সূত্র থেকে যাচাই করুন।"
    
    elif language == "ar":
        return f"📊 أسعار حزم العمرة لشهر {month} (من {country}):\n\n" \
               f"💰 الحزمة الاقتصادية:\n" \
               f"   • النطاق: ${prices['economy']['min']} - ${prices['economy']['max']}\n" \
               f"   • المتوسط: ${prices['economy']['avg']}\n\n" \
               f"💰 الحزمة المميزة:\n" \
               f"   • النطاق: ${prices['premium']['min']} - ${prices['premium']['max']}\n" \
               f"   • المتوسط: ${prices['premium']['avg']}\n\n" \
               f"💰 الحزمة الفاخرة:\n" \
               f"   • النطاق: ${prices['luxury']['min']} - ${prices['luxury']['max']}\n" \
               f"   • المتوسط: ${prices['luxury']['avg']}\n\n" \
               f"💡 نصائح:\n" \
               f"• احجز مبكراً للحصول على أسعار أفضل\n" \
               f"• قارن بين عدة وكالات سفر\n" \
               f"• تحقق من مواقع الطيران مباشرة\n" \
               f"• فكر في حزم المجموعات للحصول على خصومات\n\n" \
               f"📱 تحقق من هذه المصادر:\n" \
               f"• الخطوط السعودية: https://www.saudia.com\n" \
               f"• وكالات السفر المحلية في {country}\n\n" \
               f"⚠️ ملاحظة: تختلف الأسعار حسب جودة الفندق والمسافة من الحرم وتواريخ السفر. تحقق دائماً من المصادر الرسمية."
    
    elif language == "ur":
        return f"📊 {month} کے لیے عمرہ پیکیج کی قیمتیں ({country} سے):\n\n" \
               f"💰 اکانومی پیکیج:\n" \
               f"   • رینج: ${prices['economy']['min']} - ${prices['economy']['max']}\n" \
               f"   • اوسط: ${prices['economy']['avg']}\n\n" \
               f"💰 پریمیم پیکیج:\n" \
               f"   • رینج: ${prices['premium']['min']} - ${prices['premium']['max']}\n" \
               f"   • اوسط: ${prices['premium']['avg']}\n\n" \
               f"💰 لگژری پیکیج:\n" \
               f"   • رینج: ${prices['luxury']['min']} - ${prices['luxury']['max']}\n" \
               f"   • اوسط: ${prices['luxury']['avg']}\n\n" \
               f"💡 تجاویز:\n" \
               f"• بہتر قیمتوں کے لیے جلدی بک کریں\n" \
               f"• متعدد ٹریول ایجنسیوں کی قیمتوں کا موازنہ کریں\n" \
               f"• براہ راست ایئر لائن ویب سائٹس چیک کریں\n" \
               f"• رعایت کے لیے گروپ پیکیجز پر غور کریں\n\n" \
               f"📱 یہ ذرائع چیک کریں:\n" \
               f"• سعودی ایئر لائنز: https://www.saudia.com\n" \
               f"• {country} میں مقامی ٹریول ایجنسیاں\n\n" \
               f"⚠️ نوٹ: قیمتیں ہوٹل کی کوالٹی، حرم سے فاصلہ اور سفر کی تاریخوں پر منحصر ہوتی ہیں۔ " \
               f"ہمیشہ سرکاری ذرائع سے تصدیق کریں۔"


def extract_month_from_message(message: str) -> str:
    """Extract month name from message"""
    message_lower = message.lower()
    
    months = {
        "january": ["january", "jan", "জানুয়ারি", "يناير", "جنوری"],
        "february": ["february", "feb", "ফেব্রুয়ারি", "فبراير", "فروری"],
        "march": ["march", "mar", "মার্চ", "مارس", "مارچ"],
        "april": ["april", "apr", "এপ্রিল", "أبريل", "اپریل"],
        "may": ["may", "মে", "مايو", "مئی"],
        "june": ["june", "jun", "জুন", "يونيو", "جون"],
        "july": ["july", "jul", "জুলাই", "يوليو", "جولائی"],
        "august": ["august", "aug", "আগস্ট", "أغسطس", "اگست"],
        "september": ["september", "sep", "সেপ্টেম্বর", "سبتمبر", "ستمبر"],
        "october": ["october", "oct", "অক্টোবর", "أكتوبر", "اکتوبر"],
        "november": ["november", "nov", "নভেম্বর", "نوفمبر", "نومبر"],
        "december": ["december", "dec", "ডিসেম্বর", "ديسمبر", "دسمبر"]
    }
    
    for month, keywords in months.items():
        if any(keyword in message_lower for keyword in keywords):
            return month
    
    return "september"  # Default


def extract_country_from_message(message: str) -> str:
    """Extract country name from message"""
    message_lower = message.lower()
    
    countries = {
        "bangladesh": ["bangladesh", "bangla", "বাংলাদেশ", "بنجلاديش", "بنگلہ دیش"],
        "india": ["india", "ভারত", "الهند", "بھارت"],
        "pakistan": ["pakistan", "পাকিস্তান", "باكستان", "پاکستان"],
        "uk": ["uk", "united kingdom", "britain", "যুক্তরাজ্য"],
        "usa": ["usa", "america", "united states", "যুক্তরাষ্ট্র"]
    }
    
    for country, keywords in countries.items():
        if any(keyword in message_lower for keyword in keywords):
            return country
    
    return "bangladesh"  # Default

