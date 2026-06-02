"""
Image document parser with OCR support
"""

from pathlib import Path
from typing import Optional

try:
    from PIL import Image
    PILLOW_AVAILABLE = True
except ImportError:
    PILLOW_AVAILABLE = False

try:
    import pytesseract
    TESSERACT_AVAILABLE = True
except ImportError:
    TESSERACT_AVAILABLE = False

from .base import BaseParser
from ..core import ConversionResult, ConversionOptions
from ..exceptions import ConversionError, OCRNotAvailableError


class ImageParser(BaseParser):
    """Parser for images with OCR support (.png, .jpg, .jpeg, .gif, .bmp, .tiff)"""
    
    SUPPORTED_EXTENSIONS = ['png', 'jpg', 'jpeg', 'gif', 'bmp', 'tiff', 'webp']
    
    def __init__(self, options: Optional[ConversionOptions] = None):
        super().__init__(options)
        if not PILLOW_AVAILABLE:
            raise ImportError(
                "Image parsing requires 'Pillow'. Install with: pip install docconvert-pro[ocr]"
            )
        if not TESSERACT_AVAILABLE:
            raise OCRNotAvailableError()
    
    def parse(self, file_path: str) -> ConversionResult:
        """Parse image using OCR and convert to markdown"""
        path = self.validate_file(file_path)
        
        result = ConversionResult(
            source_path=str(path),
            source_format=path.suffix.lower().lstrip('.'),
            markdown=""
        )
        
        try:
            # Open image
            image = Image.open(path)
            
            # Get image info
            result.page_count = 1
            
            # Perform OCR
            ocr_text = pytesseract.image_to_string(
                image,
                lang=self.options.ocr_language
            )
            
            # Clean and process text
            result.markdown = self._clean_text(ocr_text)
            
            # Try to extract additional data
            try:
                data = pytesseract.image_to_data(image, output_type=pytesseract.Output.DICT)
                # Could process this data for more structured output
            except:
                pass
            
            # Calculate word count
            if result.markdown:
                result.word_count = len(result.markdown.split())
            
            # Add image reference
            result.images.append(str(path))
        
        except Exception as e:
            result.success = False
            result.errors.append(str(e))
            raise ConversionError(file_path, str(e))
        
        return result
    
    def _extract_text_with_confidence(self, image) -> tuple:
        """Extract text with confidence scores"""
        try:
            data = pytesseract.image_to_data(image, output_type=pytesseract.Output.DICT)
            
            texts = []
            confidences = []
            
            for i, text in enumerate(data['text']):
                if text.strip():
                    texts.append(text)
                    confidences.append(int(data['conf'][i]))
            
            return ' '.join(texts), confidences
        except:
            return "", []
