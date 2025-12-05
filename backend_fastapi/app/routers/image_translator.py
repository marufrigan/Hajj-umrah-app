"""
Image translation router
Handles image upload, Arabic text detection, and translation
"""
from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Optional
import io

try:
    from app.utils.image_translator import process_image_translation, detect_arabic_text_from_image, translate_arabic_to_bangla
except ImportError:
    # Image translation not available if packages are missing
    process_image_translation = None
    detect_arabic_text_from_image = None
    translate_arabic_to_bangla = None

router = APIRouter()


class ImageTranslationResponse(BaseModel):
    success: bool
    detected_text: str
    translated_text: str
    confidence: float
    source_language: str = "ar"
    target_language: str = "bn"
    error: Optional[str] = None


@router.post("/translate-image", response_model=ImageTranslationResponse)
async def translate_image_from_upload(
    file: UploadFile = File(...),
    target_language: str = "bn"
):
    """
    Upload image, detect Arabic text, and translate to selected language
    Focus: Arabic to Bangla translation
    
    Supported languages: bn (Bangla), en (English), ur (Urdu)
    """
    # Validate file type
    if not file.content_type or not file.content_type.startswith('image/'):
        raise HTTPException(
            status_code=400,
            detail="File must be an image (jpg, png, etc.)"
        )
    
    # Validate target language
    if target_language not in ["bn", "en", "ur", "ar"]:
        target_language = "bn"  # Default to Bangla
    
    try:
        # Read image data
        image_data = await file.read()
        
        # Process image: detect and translate
        result = process_image_translation(image_data, target_language)
        
        return JSONResponse(content=result)
    
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error processing image: {str(e)}"
        )


@router.post("/translate-image-base64")
async def translate_image_from_base64(
    image_base64: str,
    target_language: str = "bn"
):
    """
    Translate image from base64 encoded string
    Useful for mobile apps sending image data
    """
    try:
        # Decode base64 image
        image_data = base64.b64decode(image_base64)
        
        # Process image
        result = process_image_translation(image_data, target_language)
        
        return JSONResponse(content=result)
    
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error processing image: {str(e)}"
        )


@router.get("/image-translator-status")
async def get_translator_status():
    """
    Check if image translation services are available
    """
    try:
        import easyocr
        ocr_available = True
    except ImportError:
        ocr_available = False
    
    try:
        from deep_translator import GoogleTranslator
        translator_available = True
    except ImportError:
        translator_available = False
    
    return {
        "ocr_available": ocr_available,
        "translator_available": translator_available,
        "status": "ready" if (ocr_available and translator_available) else "not_ready",
        "message": "Image translation ready" if (ocr_available and translator_available) else "Please install required packages: easyocr, deep-translator"
    }

