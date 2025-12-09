import pytesseract
from PIL import Image
import os


class OCRService:
    def __init__(self):
        self._verify_tesseract()

    def _verify_tesseract(self):
        """Check if Tesseract is installed"""
        try:
            pytesseract.get_tesseract_version()
        except Exception as e:
            raise RuntimeError(
                "Tesseract OCR not found. Install it with: "
                "sudo apt-get install tesseract-ocr"
            ) from e

    def extract_text(self, image_path):
        """
        Extract text from image using Tesseract OCR
        Returns: extracted text or empty string on failure
        """
        try:
            if not os.path.exists(image_path):
                return ""
            
            image = Image.open(image_path)
            
            preprocessed = self._preprocess_image(image)
            
            text = pytesseract.image_to_string(
                preprocessed,
                config='--psm 6'
            )
            
            return text.strip()
        
        except Exception as e:
            print(f"OCR error: {e}")
            return ""

    def _preprocess_image(self, image):
        """Preprocess image for better OCR results"""
        try:
            from PIL import ImageEnhance, ImageFilter
            
            image = image.convert('RGB')
            
            enhancer = ImageEnhance.Contrast(image)
            image = enhancer.enhance(1.5)
            
            enhancer = ImageEnhance.Sharpness(image)
            image = enhancer.enhance(2.0)
            
            image = image.filter(ImageFilter.SHARPEN)
            
            return image
        except Exception:
            return image
