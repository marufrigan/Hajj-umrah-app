"""
Image recognition and translation utility
Detects Arabic text from images and translates to selected language (focus: Bangla)
"""
import io
import base64
from typing import Dict, Optional, Tuple

try:
    from PIL import Image
    import numpy as np
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False
    Image = None
    np = None

try:
    import easyocr
    EASYOCR_AVAILABLE = True
    # Initialize EasyOCR reader for Arabic and English
    reader = easyocr.Reader(['ar', 'en'], gpu=False)
except ImportError:
    EASYOCR_AVAILABLE = False
    reader = None

try:
    from deep_translator import GoogleTranslator
    TRANSLATOR_AVAILABLE = True
except ImportError:
    TRANSLATOR_AVAILABLE = False


def detect_arabic_text_from_image(image_data: bytes) -> Tuple[str, float]:
    """
    Detect Arabic text from image using OCR
    Returns: (detected_text, confidence_score)
    """
    if not EASYOCR_AVAILABLE or not PIL_AVAILABLE:
        return "Image processing libraries not available. Please install: Pillow, numpy, easyocr", 0.0
    
    try:
        # Convert bytes to PIL Image
        image = Image.open(io.BytesIO(image_data))
        
        # Convert to numpy array
        img_array = np.array(image)
        
        # Use EasyOCR to detect text
        results = reader.readtext(img_array)
        
        # Extract Arabic text
        arabic_texts = []
        total_confidence = 0.0
        count = 0
        
        for (bbox, text, confidence) in results:
            # Check if text contains Arabic characters
            if any('\u0600' <= char <= '\u06FF' for char in text):
                arabic_texts.append(text)
                total_confidence += confidence
                count += 1
        
        if arabic_texts:
            detected_text = ' '.join(arabic_texts)
            avg_confidence = total_confidence / count if count > 0 else 0.0
            return detected_text, avg_confidence
        else:
            return "No Arabic text detected in the image.", 0.0
    
    except Exception as e:
        return f"Error processing image: {str(e)}", 0.0


def translate_arabic_to_bangla(arabic_text: str) -> str:
    """
    Translate Arabic text to Bangla
    """
    if not TRANSLATOR_AVAILABLE:
        return "Translation service not available. Please install deep-translator."
    
    try:
        translator = GoogleTranslator(source='ar', target='bn')
        translated = translator.translate(arabic_text)
        return translated
    except Exception as e:
        return f"Translation error: {str(e)}"


def translate_arabic_to_language(arabic_text: str, target_language: str = "bn") -> str:
    """
    Translate Arabic text to target language
    Supported: bn (Bangla), en (English), ur (Urdu), ar (Arabic - no translation)
    """
    if not TRANSLATOR_AVAILABLE:
        return "Translation service not available."
    
    if target_language == "ar":
        return arabic_text  # No translation needed
    
    try:
        # Map language codes
        lang_map = {
            "bn": "bn",  # Bangla
            "en": "en",  # English
            "ur": "ur",  # Urdu
        }
        
        target = lang_map.get(target_language, "bn")
        translator = GoogleTranslator(source='ar', target=target)
        translated = translator.translate(arabic_text)
        return translated
    except Exception as e:
        return f"Translation error: {str(e)}"


def process_image_translation(image_data: bytes, target_language: str = "bn") -> Dict:
    """
    Complete pipeline: Detect Arabic text from image and translate
    Returns: {
        "detected_text": "...",
        "translated_text": "...",
        "confidence": 0.95,
        "language": "bn"
    }
    """
    # Step 1: Detect Arabic text
    detected_text, confidence = detect_arabic_text_from_image(image_data)
    
    if confidence == 0.0 or not detected_text or "error" in detected_text.lower() or "not available" in detected_text.lower():
        return {
            "success": False,
            "detected_text": detected_text,
            "translated_text": "",
            "confidence": confidence,
            "error": detected_text
        }
    
    # Step 2: Translate to target language
    translated_text = translate_arabic_to_language(detected_text, target_language)
    
    return {
        "success": True,
        "detected_text": detected_text,
        "translated_text": translated_text,
        "confidence": round(confidence, 2),
        "source_language": "ar",
        "target_language": target_language
    }

