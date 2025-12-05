"""
Language detection utility
"""
from langdetect import detect, DetectorFactory
import re

# Set seed for consistent results
DetectorFactory.seed = 0

# Language codes mapping
LANGUAGE_MAP = {
    "bn": "bangla",
    "ar": "arabic",
    "en": "english",
    "ur": "urdu"
}

# Keyword patterns for each language
BANGLA_KEYWORDS = [
    "কোথায়", "কিভাবে", "কখন", "কেন", "কি", "পানি", "তাবু", "হোটেল",
    "সাহায্য", "জরুরি", "রীতি", "হজ্জ", "ওমরাহ", "কাবা", "সাফা", "মারওয়া"
]

# Banglish (Romanized Bangla) keywords
BANGLISH_KEYWORDS = [
    "ki", "kothay", "kivabe", "kokhon", "keno", "pani", "tobu", "hotel",
    "sahajjo", "joruri", "riti", "hajj", "omrah", "kaba", "safa", "marwa",
    "bhir", "bhira", "bhira ache", "bhira beshi", "ekhon", "naki", "oi",
    "area", "tawaf", "jamarat", "arafat", "haram", "haramain"
]

ARABIC_KEYWORDS = [
    "أين", "كيف", "متى", "لماذا", "ما", "ماء", "خيمة", "فندق",
    "مساعدة", "طوارئ", "طقوس", "حج", "عمرة", "الكعبة", "الصفا", "المروة"
]

URDU_KEYWORDS = [
    "کہاں", "کیسے", "کب", "کیوں", "کیا", "پانی", "خیمہ", "ہوٹل",
    "مدد", "ایمرجنسی", "رسم", "حج", "عمرہ", "کعبہ", "صفا", "مروہ"
]


def detect_language(text: str) -> str:
    """
    Detect language from text using keyword matching and langdetect
    Returns: 'bn', 'ar', 'ur', or 'en'
    """
    text_lower = text.lower().strip()
    
    # Check for Bangla characters
    if re.search(r'[\u0980-\u09FF]', text):
        return "bn"
    
    # Check for Arabic characters
    if re.search(r'[\u0600-\u06FF]', text):
        # Check if it's Urdu (has specific Urdu characters)
        if re.search(r'[\u0670-\u06D4]', text):
            return "ur"
        return "ar"
    
    # Check for Banglish (Romanized Bangla) patterns
    banglish_patterns = [
        r'\bki\b', r'\bkothay\b', r'\bkivabe\b', r'\bbhir\b', r'\bbhira\b',
        r'\bekhon\b', r'\bnaki\b', r'\boi\b', r'\bache\b', r'\bbeshi\b'
    ]
    banglish_count = sum(1 for pattern in banglish_patterns if re.search(pattern, text_lower))
    
    # Keyword-based detection
    bangla_count = sum(1 for keyword in BANGLA_KEYWORDS if keyword in text_lower)
    banglish_keyword_count = sum(1 for keyword in BANGLISH_KEYWORDS if keyword in text_lower)
    arabic_count = sum(1 for keyword in ARABIC_KEYWORDS if keyword in text_lower)
    urdu_count = sum(1 for keyword in URDU_KEYWORDS if keyword in text_lower)
    
    # If Banglish detected, treat as Bangla
    if banglish_count > 0 or banglish_keyword_count >= 2:
        return "bn"
    if bangla_count > 0:
        return "bn"
    if arabic_count > arabic_count:
        return "ar"
    if urdu_count > 0:
        return "ur"
    
    # Fallback to langdetect
    try:
        detected = detect(text)
        if detected == "bn":
            return "bn"
        elif detected in ["ar", "fa"]:
            return "ar"
        elif detected == "ur":
            return "ur"
        else:
            return "en"
    except:
        return "en"  # Default to English

