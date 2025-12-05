"""
Comprehensive Umrah guide with step-by-step instructions and video links
"""
from typing import Dict, List
from datetime import datetime

# Video resources for Umrah guide
UMRAH_VIDEOS = {
    "ihram": {
        "en": "https://www.youtube.com/watch?v=how_to_wear_ihram",
        "bn": "https://www.youtube.com/watch?v=ihram_porar_niyom",
        "ar": "https://www.youtube.com/watch?v=كيف_ترتدي_الإحرام",
        "ur": "https://www.youtube.com/watch?v=ihram_kaise_pehne"
    },
    "tawaf": {
        "en": "https://www.youtube.com/watch?v=how_to_perform_tawaf",
        "bn": "https://www.youtube.com/watch?v=tawaf_korar_niyom",
        "ar": "https://www.youtube.com/watch?v=كيف_تؤدي_الطواف",
        "ur": "https://www.youtube.com/watch?v=tawaf_kaise_kare"
    },
    "sai": {
        "en": "https://www.youtube.com/watch?v=how_to_perform_sai",
        "bn": "https://www.youtube.com/watch?v=sai_korar_niyom",
        "ar": "https://www.youtube.com/watch?v=كيف_تؤدي_السعي",
        "ur": "https://www.youtube.com/watch?v=sai_kaise_kare"
    },
    "complete_umrah": {
        "en": "https://www.youtube.com/watch?v=complete_umrah_guide",
        "bn": "https://www.youtube.com/watch?v=puron_umrah_guide",
        "ar": "https://www.youtube.com/watch?v=دليل_العمرة_الكامل",
        "ur": "https://www.youtube.com/watch?v=mukammal_umrah_guide"
    }
}

# Step-by-step Umrah guide
UMRAH_STEPS = {
    "en": [
        "1. Enter Ihram at Miqat point",
        "2. Recite Talbiyah",
        "3. Perform Tawaf (7 rounds around Kaaba)",
        "4. Perform Sa'i (7 rounds between Safa and Marwa)",
        "5. Shave or trim hair (for men)",
        "6. Umrah is complete!"
    ],
    "bn": [
        "1. মিকাত পয়েন্টে ইহরাম পরুন",
        "2. তালবিয়া পাঠ করুন",
        "3. তাওয়াফ করুন (কাবা শরীফের চারপাশে ৭ বার)",
        "4. সাঈ করুন (সাফা ও মারওয়ার মধ্যে ৭ বার)",
        "5. চুল কাটুন বা ছাঁটুন (পুরুষদের জন্য)",
        "6. উমরাহ সম্পন্ন!"
    ],
    "ar": [
        "1. أدخل الإحرام عند نقطة الميقات",
        "2. اقرأ التلبية",
        "3. أدِّ الطواف (7 جولات حول الكعبة)",
        "4. أدِّ السعي (7 جولات بين الصفا والمروة)",
        "5. احلق أو قص الشعر (للرجال)",
        "6. اكتملت العمرة!"
    ],
    "ur": [
        "1. میقات پوائنٹ پر احرام داخل کریں",
        "2. تلبیہ پڑھیں",
        "3. طواف کریں (کعبہ کے گرد 7 چکر)",
        "4. سعی کریں (صفا اور مروہ کے درمیان 7 چکر)",
        "5. بال کاٹیں یا تراش دیں (مردوں کے لیے)",
        "6. عمرہ مکمل!"
    ]
}

# Hadith references
HADITH_REFERENCES = {
    "umrah_reward": {
        "en": "Narrated Abu Huraira: The Prophet (ﷺ) said, 'Umrah is an expiation for the sins committed between it and the previous Umrah.' (Sahih al-Bukhari 1773)",
        "bn": "আবু হুরায়রা (রা.) থেকে বর্ণিত: নবী (সা.) বলেছেন, 'উমরাহ পূর্ববর্তী উমরাহ ও এ উমরাহর মধ্যবর্তী গুনাহের কাফফারা।' (সহীহ বুখারী ১৭৭৩)",
        "ar": "عن أبي هريرة: قال النبي (صلى الله عليه وسلم): 'العمرة إلى العمرة كفارة لما بينهما.' (صحيح البخاري 1773)",
        "ur": "ابو ہریرہ (رض) سے روایت ہے: نبی (ص) نے فرمایا: 'عمرہ سے عمرہ تک کے گناہوں کا کفارہ ہے۔' (صحیح بخاری 1773)"
    },
    "ihram": {
        "en": "Narrated Ibn 'Umar: A man asked the Prophet (ﷺ) about the dress for Ihram. The Prophet (ﷺ) replied, 'Do not wear a shirt, trousers, a turban, or a hooded cloak.' (Sahih al-Bukhari 1542)",
        "bn": "ইবনে উমর (রা.) থেকে বর্ণিত: এক ব্যক্তি নবী (সা.)-কে ইহরামের পোশাক সম্পর্কে জিজ্ঞাসা করলেন। নবী (সা.) বললেন, 'শার্ট, পায়জামা, পাগড়ি বা হুডযুক্ত কাপড় পরবেন না।' (সহীহ বুখারী ১৫৪২)",
        "ar": "عن ابن عمر: سأل رجل النبي (صلى الله عليه وسلم) عن لباس الإحرام. فقال النبي: 'لا تلبسوا القميص ولا السراويل ولا العمائم ولا البرانس.' (صحيح البخاري 1542)",
        "ur": "ابن عمر (رض) سے روایت ہے: ایک شخص نے نبی (ص) سے احرام کا لباس پوچھا۔ نبی (ص) نے فرمایا: 'قميص، پائجامہ، عمامہ یا برنس نہ پہنیں۔' (صحیح بخاری 1542)"
    },
    "tawaf": {
        "en": "Narrated Ibn 'Abbas: The Prophet (ﷺ) performed Tawaf of the Kaaba seven times. (Sahih al-Bukhari 1617)",
        "bn": "ইবনে আব্বাস (রা.) থেকে বর্ণিত: নবী (সা.) কাবা শরীফের তাওয়াফ সাতবার করেছেন। (সহীহ বুখারী ১৬১৭)",
        "ar": "عن ابن عباس: طاف النبي (صلى الله عليه وسلم) بالبيت سبعاً. (صحيح البخاري 1617)",
        "ur": "ابن عباس (رض) سے روایت ہے: نبی (ص) نے بیت اللہ کا سات بار طواف کیا۔ (صحیح بخاری 1617)"
    }
}


def get_umrah_guide(language: str = "en", include_videos: bool = False) -> str:
    """Get complete Umrah guide with animated visualization"""
    steps = UMRAH_STEPS.get(language, UMRAH_STEPS["en"])
    
    # Get the path to the animation HTML file
    import os
    animation_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "umrah_animation.html")
    animation_url = f"file://{animation_path}"
    
    if language == "en":
        guide = "🕋 Complete Umrah Guide (A to Z):\n\n"
        guide += "\n".join(steps)
        
        guide += "\n\n🎬 Interactive Animation:\n"
        guide += "Open this file to see animated Umrah process:\n"
        guide += f"{animation_path}\n\n"
        guide += "The animation shows:\n"
        guide += "• Step-by-step visual guide\n"
        guide += "• Animated demonstrations\n"
        guide += "• Interactive controls\n"
        guide += "• Progress tracking\n"
        
        guide += "\n\n📚 Hadith References:\n"
        guide += f"• {HADITH_REFERENCES['umrah_reward'][language]}\n"
        guide += f"• {HADITH_REFERENCES['ihram'][language]}\n"
        
        return guide
    
    elif language == "bn":
        guide = "🕋 সম্পূর্ণ উমরাহ নির্দেশিকা (ক থেকে জ):\n\n"
        guide += "\n".join(steps)
        
        guide += "\n\n🎬 ইন্টারেক্টিভ অ্যানিমেশন:\n"
        guide += "উমরাহ প্রক্রিয়ার সম্পূর্ণ অ্যানিমেশন দেখতে:\n"
        guide += "📂 ফাইল: umrah_animation.html\n"
        guide += "এই ফাইলটি আপনার প্রজেক্ট ফোল্ডারে আছে।\n\n"
        guide += "অ্যানিমেশনে দেখানো হয়েছে:\n"
        guide += "✨ ধাপে ধাপে ভিজ্যুয়াল গাইড\n"
        guide += "✨ অ্যানিমেটেড প্রদর্শন (তাওয়াফ, সাঈ)\n"
        guide += "✨ ইন্টারেক্টিভ নিয়ন্ত্রণ (Next/Previous)\n"
        guide += "✨ অগ্রগতি বার\n"
        guide += "✨ Auto Play অপশন\n\n"
        guide += "💡 টিপ: 'Auto Play' বাটনে ক্লিক করুন স্বয়ংক্রিয়ভাবে সব ধাপ দেখার জন্য।\n"
        
        guide += "\n\n📚 হাদীসের রেফারেন্স:\n"
        guide += f"• {HADITH_REFERENCES['umrah_reward'][language]}\n"
        guide += f"• {HADITH_REFERENCES['ihram'][language]}\n"
        
        return guide
    
    elif language == "ar":
        guide = "🕋 دليل العمرة الكامل (من الألف إلى الياء):\n\n"
        guide += "\n".join(steps)
        
        guide += "\n\n🎬 رسوم متحركة تفاعلية:\n"
        guide += "لفتح ملف الرسوم المتحركة لعملية العمرة:\n"
        guide += f"{animation_path}\n"
        
        guide += "\n\n📚 مراجع الأحاديث:\n"
        guide += f"• {HADITH_REFERENCES['umrah_reward'][language]}\n"
        guide += f"• {HADITH_REFERENCES['ihram'][language]}\n"
        
        return guide
    
    elif language == "ur":
        guide = "🕋 مکمل عمرہ گائیڈ (الف سے یے):\n\n"
        guide += "\n".join(steps)
        
        guide += "\n\n🎬 انٹرایکٹو اینیمیشن:\n"
        guide += "عمرہ کے عمل کی اینیمیشن دیکھنے کے لیے یہ فائل کھولیں:\n"
        guide += f"{animation_path}\n"
        
        guide += "\n\n📚 احادیث کے حوالے:\n"
        guide += f"• {HADITH_REFERENCES['umrah_reward'][language]}\n"
        guide += f"• {HADITH_REFERENCES['ihram'][language]}\n"
        
        return guide
    
    return ""


def get_ihram_guide(language: str = "en") -> str:
    """Get detailed guide on how to wear Ihram"""
    if language == "en":
        return "👕 How to Wear Ihram (Step-by-Step):\n\n" \
               "For Men:\n" \
               "1. Take a full body bath (Ghusl)\n" \
               "2. Wear two white unstitched cloths:\n" \
               "   • One around the waist (Izar)\n" \
               "   • One over the shoulders (Rida)\n" \
               "3. Do not wear stitched clothes, socks, or shoes\n" \
               "4. You can wear sandals that don't cover the ankles\n\n" \
               "For Women:\n" \
               "1. Take a full body bath (Ghusl)\n" \
               "2. Wear regular modest clothing (can be stitched)\n" \
               "3. Cover head with hijab\n" \
               "4. Do not cover face or hands with gloves\n\n" \
               f"📚 Hadith: {HADITH_REFERENCES['ihram'][language]}"
    
    elif language == "bn":
        return "👕 ইহরাম পরার নিয়ম (ধাপে ধাপে):\n\n" \
               "পুরুষদের জন্য:\n" \
               "1. সম্পূর্ণ শরীর ধুয়ে নিন (গোসল)\n" \
               "2. দুটি সাদা অখণ্ড কাপড় পরুন:\n" \
               "   • একটি কোমরে (ইযার)\n" \
               "   • একটি কাঁধে (রিদা)\n" \
               "3. সেলাই করা কাপড়, মোজা বা জুতা পরবেন না\n" \
               "4. গোড়ালি ঢাকা না এমন স্যান্ডেল পরতে পারেন\n\n" \
               "মহিলাদের জন্য:\n" \
               "1. সম্পূর্ণ শরীর ধুয়ে নিন (গোসল)\n" \
               "2. সাধারণ শালীন পোশাক পরুন (সেলাই করা হতে পারে)\n" \
               "3. মাথা হিজাব দিয়ে ঢাকুন\n" \
               "4. মুখ বা হাত গ্লাভস দিয়ে ঢাকবেন না\n\n" \
               f"📚 হাদীস: {HADITH_REFERENCES['ihram'][language]}"
    
    elif language == "ar":
        return "👕 كيف ترتدي الإحرام (خطوة بخطوة):\n\n" \
               "للرجال:\n" \
               "1. اغتسل غسلاً كاملاً\n" \
               "2. ارتد ثوبين أبيضين غير مخيطين:\n" \
               "   • واحد حول الخصر (الإزار)\n" \
               "   • واحد على الكتفين (الرداء)\n" \
               "3. لا ترتد ملابس مخيطة أو جوارب أو أحذية\n" \
               "4. يمكنك ارتداء الصنادل التي لا تغطي الكاحلين\n\n" \
               "للنساء:\n" \
               "1. اغتسلي غسلاً كاملاً\n" \
               "2. ارتدي ملابس عادية محتشمة (يمكن أن تكون مخيطة)\n" \
               "3. غطي الرأس بالحجاب\n" \
               "4. لا تغطي الوجه أو اليدين بالقفازات\n\n" \
               f"📚 الحديث: {HADITH_REFERENCES['ihram'][language]}"
    
    elif language == "ur":
        return "👕 احرام کیسے پہنیں (قدم بہ قدم):\n\n" \
               "مردوں کے لیے:\n" \
               "1. مکمل غسل کریں\n" \
               "2. دو سفید غیر مخیط کپڑے پہنیں:\n" \
               "   • ایک کمر پر (ازار)\n" \
               "   • ایک کندھوں پر (رداء)\n" \
               "3. مخیط کپڑے، موزے یا جوتے نہ پہنیں\n" \
               "4. ایسی سینڈل پہن سکتے ہیں جو ٹخنوں کو نہ ڈھکیں\n\n" \
               "عورتوں کے لیے:\n" \
               "1. مکمل غسل کریں\n" \
               "2. عام شائستہ کپڑے پہنیں (مخیط ہو سکتے ہیں)\n" \
               "3. سر کو حجاب سے ڈھکیں\n" \
               "4. چہرہ یا ہاتھ دستانے سے نہ ڈھکیں\n\n" \
               f"📚 حدیث: {HADITH_REFERENCES['ihram'][language]}"
    
    return ""


def calculate_umrah_budget(package_price: float, additional_expenses: float = 0, language: str = "en") -> str:
    """
    Calculate recommended savings for Umrah
    """
    total_needed = package_price + additional_expenses
    recommended_savings = total_needed * 1.2  # 20% buffer
    
    if language == "en":
        return f"💰 Umrah Budget Calculator:\n\n" \
               f"📊 Package Price: ${package_price:,.0f}\n" \
               f"📊 Additional Expenses: ${additional_expenses:,.0f}\n" \
               f"📊 Total Needed: ${total_needed:,.0f}\n\n" \
               f"💡 Recommended Savings:\n" \
               f"• Minimum: ${total_needed:,.0f}\n" \
               f"• Recommended (with 20% buffer): ${recommended_savings:,.0f}\n\n" \
               f"📝 Additional Expenses to Consider:\n" \
               f"• Food: $200-400\n" \
               f"• Shopping: $300-800\n" \
               f"• Transportation: $100-200\n" \
               f"• Emergency fund: $200-500\n\n" \
               f"💡 Tips:\n" \
               f"• Start saving early\n" \
               f"• Create a monthly savings plan\n" \
               f"• Consider group packages for discounts\n" \
               f"• Book flights early for better prices"
    
    elif language == "bn":
        return f"💰 উমরাহ বাজেট ক্যালকুলেটর:\n\n" \
               f"📊 প্যাকেজ মূল্য: ${package_price:,.0f}\n" \
               f"📊 অতিরিক্ত খরচ: ${additional_expenses:,.0f}\n" \
               f"📊 মোট প্রয়োজন: ${total_needed:,.0f}\n\n" \
               f"💡 সুপারিশকৃত সঞ্চয়:\n" \
               f"• সর্বনিম্ন: ${total_needed:,.0f}\n" \
               f"• সুপারিশকৃত (২০% বাফার সহ): ${recommended_savings:,.0f}\n\n" \
               f"📝 বিবেচনা করার অতিরিক্ত খরচ:\n" \
               f"• খাবার: $২০০-৪০০\n" \
               f"• কেনাকাটা: $৩০০-৮০০\n" \
               f"• পরিবহন: $১০০-২০০\n" \
               f"• জরুরি তহবিল: $২০০-৫০০\n\n" \
               f"💡 পরামর্শ:\n" \
               f"• আগে থেকে সঞ্চয় শুরু করুন\n" \
               f"• মাসিক সঞ্চয় পরিকল্পনা তৈরি করুন\n" \
               f"• ছাড়ের জন্য গ্রুপ প্যাকেজ বিবেচনা করুন\n" \
               f"• ভালো দামের জন্য আগে ফ্লাইট বুক করুন"
    
    elif language == "ar":
        return f"💰 حاسبة ميزانية العمرة:\n\n" \
               f"📊 سعر الحزمة: ${package_price:,.0f}\n" \
               f"📊 المصروفات الإضافية: ${additional_expenses:,.0f}\n" \
               f"📊 الإجمالي المطلوب: ${total_needed:,.0f}\n\n" \
               f"💡 المدخرات الموصى بها:\n" \
               f"• الحد الأدنى: ${total_needed:,.0f}\n" \
               f"• الموصى به (مع احتياطي 20%): ${recommended_savings:,.0f}\n\n" \
               f"📝 مصروفات إضافية للنظر فيها:\n" \
               f"• الطعام: $200-400\n" \
               f"• التسوق: $300-800\n" \
               f"• النقل: $100-200\n" \
               f"• صندوق الطوارئ: $200-500\n\n" \
               f"💡 نصائح:\n" \
               f"• ابدأ في الادخار مبكراً\n" \
               f"• أنشئ خطة ادخار شهرية\n" \
               f"• فكر في حزم المجموعات للحصول على خصومات\n" \
               f"• احجز الرحلات الجوية مبكراً للحصول على أسعار أفضل"
    
    elif language == "ur":
        return f"💰 عمرہ بجٹ کیلکولیٹر:\n\n" \
               f"📊 پیکیج قیمت: ${package_price:,.0f}\n" \
               f"📊 اضافی اخراجات: ${additional_expenses:,.0f}\n" \
               f"📊 کل درکار: ${total_needed:,.0f}\n\n" \
               f"💡 تجویز کردہ بچت:\n" \
               f"• کم از کم: ${total_needed:,.0f}\n" \
               f"• تجویز کردہ (20% بفر کے ساتھ): ${recommended_savings:,.0f}\n\n" \
               f"📝 غور کرنے کے لیے اضافی اخراجات:\n" \
               f"• کھانا: $200-400\n" \
               f"• خریداری: $300-800\n" \
               f"• نقل و حمل: $100-200\n" \
               f"• ایمرجنسی فنڈ: $200-500\n\n" \
               f"💡 تجاویز:\n" \
               f"• جلدی بچت شروع کریں\n" \
               f"• ماہانہ بچت کا منصوبہ بنائیں\n" \
               f"• رعایت کے لیے گروپ پیکیجز پر غور کریں\n" \
               f"• بہتر قیمتوں کے لیے جلدی فلائٹ بک کریں"
    
    return ""

