"""
Intent classification using keyword matching
"""
import json
import os
from pathlib import Path

# Intent keywords for each language
INTENT_KEYWORDS = {
    "find_water": {
        "bn": ["পানি", "জল", "পানির", "পানি কোথায়", "পানি পাওয়া"],
        "ar": ["ماء", "مياه", "أين الماء", "ماء"],
        "en": ["water", "where water", "find water", "drinking water"],
        "ur": ["پانی", "پانی کہاں", "پانی ملے گا"]
    },
    "find_tent": {
        "bn": ["তাবু", "তাবু কোথায়", "তাবু খুঁজুন", "আমার তাবু"],
        "ar": ["خيمة", "أين الخيمة", "خيمتي", "خيمة"],
        "en": ["tent", "where tent", "find tent", "my tent"],
        "ur": ["خیمہ", "خیمہ کہاں", "میرا خیمہ"]
    },
    "find_hotel": {
        "bn": ["হোটেল", "হোটেল কোথায়", "হোটেল খুঁজুন", "আমার হোটেল"],
        "ar": ["فندق", "أين الفندق", "فندقي", "فندق"],
        "en": ["hotel", "where hotel", "find hotel", "my hotel"],
        "ur": ["ہوٹل", "ہوٹل کہاں", "میرا ہوٹل"]
    },
    "help_ritual": {
        "bn": ["রীতি", "হজ্জ", "ওমরাহ", "কিভাবে", "কাবা", "তাওয়াফ", "সাঈ", "জামারাত"],
        "ar": ["طقوس", "حج", "عمرة", "كيف", "الكعبة", "طواف", "سعي", "الجمارات"],
        "en": ["ritual", "hajj", "umrah", "how to", "kaaba", "tawaf", "sai", "jamarat"],
        "ur": ["رسم", "حج", "عمرہ", "کیسے", "کعبہ", "طواف", "سعی", "جمارات"]
    },
    "find_location": {
        "bn": ["কোথায়", "লোকেশন", "গেট", "দরজা", "কিং", "ফাহাদ", "অবস্থান"],
        "ar": ["أين", "موقع", "باب", "بوابة", "الملك", "فهد", "موقع"],
        "en": ["where", "location", "gate", "door", "king", "fahad", "fahd", "find", "directions"],
        "ur": ["کہاں", "مقام", "دروازہ", "باب", "بادشاہ", "فہد", "مقام"]
    },
    "crowd_status": {
        "bn": ["ভিড়", "ভিড় আছে", "ভিড় বেশি", "ভিড় কম", "জনসমাগম", "কেমন ভিড়", "ভিড়", "ভিড় আছে", "ভিড় বেশি", "কি ভিড়", "কেমন ভিড়", "ভিড় কেমন", "ভিড় কেমন"],
        "ar": ["ازدحام", "مزدحم", "مزدحم جدا", "ازدحام قليل", "كيف الازدحام", "هل مزدحم", "كثافة"],
        "en": ["crowd", "crowded", "busy", "how crowded", "is it crowded", "crowd status", "people", "density"],
        "ur": ["بھیڑ", "بھیڑ ہے", "بھیڑ زیادہ", "بھیڑ کم", "کیسا بھیڑ", "کیا بھیڑ"]
    },
    "prayer_imam": {
        "bn": ["ইমাম", "নামাজ", "সালাত", "কোন ইমাম", "ইমাম কে", "নামাজের ইমাম", "সালাতের ইমাম", "ফজর", "যোহর", "আসর", "মাগরিব", "ইশা"],
        "ar": ["إمام", "صلاة", "من الإمام", "إمام الصلاة", "الفجر", "الظهر", "العصر", "المغرب", "العشاء"],
        "en": ["imam", "prayer", "salah", "who is imam", "which imam", "imam for", "fajr", "dhuhr", "asr", "maghrib", "isha"],
        "ur": ["امام", "نماز", "صلوۃ", "کون امام", "امام کون", "نماز کا امام", "فجر", "ظہر", "عصر", "مغرب", "عشاء"]
    },
    "umrah_price": {
        "bn": ["উমরাহ", "উমরাহর দাম", "উমরাহ প্যাকেজ", "টিকেট", "দাম", "কত টাকা", "কত খরচ", "সেপ্টেম্বর", "সেপ্টেম্বরে"],
        "ar": ["عمرة", "سعر العمرة", "حزمة العمرة", "تذكرة", "سعر", "كم يكلف", "سبتمبر"],
        "en": ["umrah", "umrah price", "umrah package", "ticket price", "cost", "how much", "september", "price"],
        "ur": ["عمرہ", "عمرہ کی قیمت", "عمرہ پیکیج", "ٹکٹ کی قیمت", "لاگت", "کتنا", "ستمبر"]
    },
    "umrah_guide": {
        "bn": ["উমরাহ গাইড", "উমরাহ কিভাবে", "উমরাহ করার নিয়ম", "ইহরাম", "তাওয়াফ", "সাঈ", "ভিডিও"],
        "ar": ["دليل العمرة", "كيف العمرة", "طريقة العمرة", "إحرام", "طواف", "سعي", "فيديو"],
        "en": ["umrah guide", "how to umrah", "umrah steps", "ihram", "tawaf", "sai", "video"],
        "ur": ["عمرہ گائیڈ", "عمرہ کیسے", "عمرہ کا طریقہ", "احرام", "طواف", "سعی", "ویڈیو"]
    },
    "budget_calculator": {
        "bn": ["বাজেট", "কত টাকা", "কত সঞ্চয়", "খরচ", "ক্যালকুলেটর", "কত লাগবে"],
        "ar": ["ميزانية", "كم يكلف", "كم توفير", "مصروفات", "حاسبة"],
        "en": ["budget", "how much", "savings", "cost", "calculator", "how much needed"],
        "ur": ["بجٹ", "کتنا", "کتنی بچت", "لاگت", "کیلکولیٹر", "کتنا درکار"]
    },
    "emergency": {
        "bn": ["জরুরি", "সাহায্য", "বিপদ", "হাসপাতাল", "ডাক্তার"],
        "ar": ["طوارئ", "مساعدة", "خطر", "مستشفى", "طبيب"],
        "en": ["emergency", "help", "danger", "hospital", "doctor"],
        "ur": ["ایمرجنسی", "مدد", "خطرہ", "ہسپتال", "ڈاکٹر"]
    },
    "information": {
        "bn": ["তথ্য", "জানতে", "কি", "কেন", "কখন"],
        "ar": ["معلومات", "معرفة", "ما", "لماذا", "متى"],
        "en": ["information", "know", "what", "why", "when"],
        "ur": ["معلومات", "جاننا", "کیا", "کیوں", "کب"]
    },
    "change_language": {
        "bn": ["ভাষা", "ভাষা পরিবর্তন", "বাংলা", "ইংরেজি", "আরবি"],
        "ar": ["لغة", "تغيير اللغة", "عربي", "إنجليزي"],
        "en": ["language", "change language", "english", "arabic", "bangla"],
        "ur": ["زبان", "زبان تبدیل", "اردو", "انگریزی", "عربی"]
    }
}

# Load responses from JSON file
RESPONSES_FILE = Path(__file__).parent.parent / "responses.json"


def load_responses():
    """Load multilingual responses from JSON file"""
    if RESPONSES_FILE.exists():
        with open(RESPONSES_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def classify_intent(message: str, language: str = "en") -> str:
    """
    Classify user intent from message
    Returns: intent name (find_water, find_tent, etc.)
    """
    message_lower = message.lower().strip()
    
    # Banglish (Romanized Bangla) crowd keywords
    banglish_crowd_keywords = ["bhir", "bhira", "bhir ache", "bhir beshi", "ki bhir", "kemon bhir", "bhir kemon"]
    
    # Check for Banglish crowd queries (even if language is detected as English)
    if any(keyword in message_lower for keyword in banglish_crowd_keywords):
        # Also check for area names
        if any(area in message_lower for area in ["tawaf", "area", "ekhon", "naki", "oi"]):
            return "crowd_status"
    
    # Priority order: check specific intents first
    priority_intents = ["emergency", "umrah_price", "umrah_guide", "budget_calculator", "prayer_imam", "crowd_status", "find_location", "find_water", "find_tent", "find_hotel", "help_ritual"]
    
    # Check priority intents first
    for intent in priority_intents:
        if intent in INTENT_KEYWORDS:
            keywords_by_lang = INTENT_KEYWORDS[intent]
            if language in keywords_by_lang:
                keywords = keywords_by_lang[language]
                if any(keyword in message_lower for keyword in keywords):
                    return intent
    
    # Check remaining intents
    for intent, keywords_by_lang in INTENT_KEYWORDS.items():
        if intent not in priority_intents:
            if language in keywords_by_lang:
                keywords = keywords_by_lang[language]
                if any(keyword in message_lower for keyword in keywords):
                    return intent
    
    # Check for location queries (gate, door, etc.)
    location_keywords = ["gate", "door", "entrance", "exit", "king", "fahad", "fahd", "where is"]
    if any(keyword in message_lower for keyword in location_keywords):
        return "find_location"
    
    # Check for Umrah price queries (including Banglish)
    umrah_price_keywords = ["umrah", "umrah price", "ticket", "package", "september", "cost", "dollar", "টাকা", "দাম", "কত", "umrah er dam", "umrah package"]
    if any(keyword in message_lower for keyword in umrah_price_keywords) and any(word in message_lower for word in ["price", "cost", "dam", "দাম", "কত", "ticket"]):
        return "umrah_price"
    
    # Check for Umrah guide queries
    umrah_guide_keywords = ["umrah guide", "how to umrah", "umrah korar", "umrah kivabe", "ihram", "ইহরাম", "video", "ভিডিও"]
    if any(keyword in message_lower for keyword in umrah_guide_keywords):
        return "umrah_guide"
    
    # Check for budget queries
    budget_keywords = ["budget", "savings", "savings", "কত টাকা", "কত সঞ্চয়", "calculator", "ক্যালকুলেটর"]
    if any(keyword in message_lower for keyword in budget_keywords):
        return "budget_calculator"
    
    # Check for crowd queries (including Banglish)
    crowd_keywords = ["crowd", "crowded", "busy", "people", "how many", "is it", "bhir", "bhira"]
    if any(keyword in message_lower for keyword in crowd_keywords):
        return "crowd_status"
    
    # Default to information if no match
    return "information"


def get_response(intent: str, language: str = "en") -> str:
    """
    Get response text for intent in specified language
    """
    responses = load_responses()
    
    # Try to get from JSON file
    if intent in responses and language in responses[intent]:
        return responses[intent][language]
    
    # Fallback responses
    fallback_responses = {
        "find_water": {
            "bn": "পানির জন্য, দয়া করে নিকটতম পানির স্টেশন খুঁজুন।",
            "ar": "للماء، يرجى البحث عن محطة مياه قريبة.",
            "en": "For water, please find the nearest water station.",
            "ur": "پانی کے لیے، براہ کرم قریبی پانی کا اسٹیشن تلاش کریں۔"
        },
        "find_tent": {
            "bn": "আপনার তাবু খুঁজতে, দয়া করে 'আমার তাবু' বাটনে ক্লিক করুন।",
            "ar": "للعثور على خيمتك، يرجى النقر على زر 'خيمتي'.",
            "en": "To find your tent, please click the 'Find My Tent' button.",
            "ur": "اپنا خیمہ تلاش کرنے کے لیے، براہ کرم 'میرا خیمہ' بٹن پر کلک کریں۔"
        },
        "find_hotel": {
            "bn": "আপনার হোটেল খুঁজতে, দয়া করে 'আমার হোটেল' বাটনে ক্লিক করুন।",
            "ar": "للعثور على فندقك، يرجى النقر على زر 'فندقي'.",
            "en": "To find your hotel, please click the 'Find My Hotel' button.",
            "ur": "اپنا ہوٹل تلاش کرنے کے لیے، براہ کرم 'میرا ہوٹل' بٹن پر کلک کریں۔"
        },
        "help_ritual": {
            "bn": "হজ্জ/ওমরাহ রীতির জন্য, দয়া করে 'রীতি নির্দেশিকা' বিভাগে যান। আপনি সেখানে ধাপে ধাপে নির্দেশনা পাবেন।\n\nতাওয়াফ: কাবা শরীফের চারপাশে ৭ বার প্রদক্ষিণ করুন।\nসাঈ: সাফা ও মারওয়া পাহাড়ের মধ্যে ৭ বার দৌড়ান।\nজামারাত: তিনটি স্তম্ভে পাথর নিক্ষেপ করুন।",
            "ar": "لطقوس الحج/العمرة، يرجى الانتقال إلى قسم 'دليل الطقوس'. ستجد هناك تعليمات خطوة بخطوة.\n\nالطواف: اطوف حول الكعبة 7 مرات.\nالسعي: اسع بين الصفا والمروة 7 مرات.\nالجمارات: ارمي الحجارة على الأعمدة الثلاثة.",
            "en": "For Hajj/Umrah rituals, please go to the 'Ritual Guide' section. You'll find step-by-step instructions there.\n\nTawaf: Circle the Kaaba 7 times counterclockwise.\nSa'i: Walk/run between Safa and Marwa hills 7 times.\nJamarat: Throw stones at the three pillars.",
            "ur": "حج/عمرہ کی رسومات کے لیے، براہ کرم 'رسم گائیڈ' سیکشن پر جائیں۔ آپ کو وہاں قدم بہ قدم ہدایات ملیں گی۔\n\nطواف: کعبہ کے گرد 7 بار چکر لگائیں۔\nسعی: صفا اور مروہ پہاڑیوں کے درمیان 7 بار چلیں/دوڑیں۔\nجمارات: تین ستونوں پر پتھر پھینکیں۔"
        },
        "find_location": {
            "bn": "অবস্থান সম্পর্কে জানতে, দয়া করে অ্যাপের 'নেভিগেশন' বিভাগ ব্যবহার করুন। এটি আপনাকে GPS নির্দেশনা এবং মানচিত্র দেবে।",
            "ar": "لمعلومات الموقع، يرجى استخدام قسم 'التنقل' في التطبيق. سيوفر لك اتجاهات GPS وخريطة.",
            "en": "For location information, please use the 'Navigation' section in the app. It will provide you with GPS directions and a map.",
            "ur": "مقام کی معلومات کے لیے، براہ کرم ایپ میں 'نیویگیشن' سیکشن استعمال کریں۔ یہ آپ کو GPS ہدایات اور نقشہ فراہم کرے گا۔"
        },
        "crowd_status": {
            "bn": "ভিড়ের অবস্থা জানতে, দয়া করে 'সতর্কতা' বিভাগে যান। আপনি সেখানে রিয়েল-টাইম ভিড়ের তথ্য পাবেন।",
            "ar": "لمعرفة حالة الازدحام، يرجى الانتقال إلى قسم 'التنبيهات'. ستجد هناك معلومات الازدحام في الوقت الفعلي.",
            "en": "For crowd status, please check the 'Alerts' section. You'll find real-time crowd information there.",
            "ur": "بھیڑ کی صورتحال جاننے کے لیے، براہ کرم 'انتباہات' سیکشن چیک کریں۔ آپ کو وہاں رئیل ٹائم بھیڑ کی معلومات ملیں گی۔"
        },
        "emergency": {
            "bn": "জরুরি সাহায্যের জন্য, দয়া করে 'জরুরি' বাটনে ক্লিক করুন অথবা ৯৯৯ নম্বরে কল করুন।",
            "ar": "للطوارئ، يرجى النقر على زر 'طوارئ' أو الاتصال بـ 999.",
            "en": "For emergency help, please click the 'Emergency' button or call 999.",
            "ur": "ایمرجنسی مدد کے لیے، براہ کرم 'ایمرجنسی' بٹن پر کلک کریں یا 999 پر کال کریں۔"
        },
        "information": {
            "bn": "আমি কীভাবে সাহায্য করতে পারি? আপনি পানি, তাবু, হোটেল, রীতি বা জরুরি সাহায্য সম্পর্কে জানতে পারেন।",
            "ar": "كيف يمكنني المساعدة؟ يمكنك معرفة المزيد عن الماء أو الخيمة أو الفندق أو الطقوس أو الطوارئ.",
            "en": "How can I help? You can ask about water, tent, hotel, rituals, or emergency help.",
            "ur": "میں کیسے مدد کر سکتا ہوں؟ آپ پانی، خیمہ، ہوٹل، رسومات، یا ایمرجنسی مدد کے بارے میں پوچھ سکتے ہیں۔"
        },
        "change_language": {
            "bn": "ভাষা পরিবর্তন করতে, দয়া করে সেটিংসে যান।",
            "ar": "لتغيير اللغة، يرجى الانتقال إلى الإعدادات.",
            "en": "To change language, please go to Settings.",
            "ur": "زبان تبدیل کرنے کے لیے، براہ کرم سیٹنگز پر جائیں۔"
        },
        "prayer_imam": {
            "bn": "নামাজের ইমাম সম্পর্কে জানতে, দয়া করে অফিসিয়াল হারামাইন ওয়েবসাইট চেক করুন।",
            "ar": "لمعرفة إمام الصلاة، يرجى التحقق من موقع الحرمين الرسمي.",
            "en": "For prayer imam information, please check the official Haramain website.",
            "ur": "نماز کے امام کے بارے میں جاننے کے لیے، براہ کرم سرکاری حریمین ویب سائٹ چیک کریں۔"
        },
        "umrah_price": {
            "bn": "আমি আপনার জন্য উমরাহ প্যাকেজের সম্পূর্ণ তথ্য সংগ্রহ করছি...",
            "ar": "أجمع معلومات كاملة عن حزمة العمرة لك...",
            "en": "Gathering complete Umrah package information for you...",
            "ur": "آپ کے لیے عمرہ پیکیج کی مکمل معلومات جمع کر رہا ہوں..."
        },
        "umrah_guide": {
            "bn": "উমরাহ নির্দেশিকা সম্পর্কে জানতে, দয়া করে 'রীতি নির্দেশিকা' বিভাগে যান।",
            "ar": "لمعرفة دليل العمرة، يرجى الانتقال إلى قسم 'دليل الطقوس'.",
            "en": "For Umrah guide, please go to the 'Ritual Guide' section.",
            "ur": "عمرہ گائیڈ کے بارے میں جاننے کے لیے، براہ کرم 'رسم گائیڈ' سیکشن پر جائیں۔"
        },
        "budget_calculator": {
            "bn": "বাজেট ক্যালকুলেটর সম্পর্কে জানতে, দয়া করে প্যাকেজ মূল্য উল্লেখ করুন।",
            "ar": "لمعرفة حاسبة الميزانية، يرجى ذكر سعر الحزمة.",
            "en": "For budget calculator, please mention the package price.",
            "ur": "بجٹ کیلکولیٹر کے بارے میں جاننے کے لیے، براہ کرم پیکیج قیمت ذکر کریں۔"
        }
    }
    
    if intent in fallback_responses and language in fallback_responses[intent]:
        return fallback_responses[intent][language]
    
    return "I'm sorry, I didn't understand. How can I help you?"

