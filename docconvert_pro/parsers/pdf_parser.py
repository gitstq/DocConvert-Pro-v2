"""
PDF document parser
"""

import io
from pathlib import Path
from typing import Optional, List
import re

try:
    import pdfplumber
    PDFPLUMBER_AVAILABLE = True
except ImportError:
    PDFPLUMBER_AVAILABLE = False

try:
    import pytesseract
    from PIL import Image
    TESSERACT_AVAILABLE = True
except ImportError:
    TESSERACT_AVAILABLE = False

from .base import BaseParser
from ..core import ConversionResult, ConversionOptions
from ..exceptions import ConversionError, OCRNotAvailableError


class PDFParser(BaseParser):
    """Parser for PDF documents"""
    
    SUPPORTED_EXTENSIONS = ['pdf']
    
    def __init__(self, options: Optional[ConversionOptions] = None):
        super().__init__(options)
        if not PDFPLUMBER_AVAILABLE:
            raise ImportError(
                "PDF parsing requires 'pdfplumber'. Install with: pip install docconvert-pro[pdf]"
            )
    
    def parse(self, file_path: str) -> ConversionResult:
        """Parse PDF and convert to markdown"""
        path = self.validate_file(file_path)
        
        result = ConversionResult(
            source_path=str(path),
            source_format="pdf",
            markdown=""
        )
        
        try:
            with pdfplumber.open(path) as pdf:
                result.page_count = len(pdf.pages)
                
                # Extract metadata
                if pdf.metadata:
                    result.title = pdf.metadata.get('Title')
                    result.author = pdf.metadata.get('Author')
                    result.creation_date = pdf.metadata.get('CreationDate')
                
                content_parts = []
                tables = []
                
                for i, page in enumerate(pdf.pages):
                    page_text = ""
                    
                    # Try to extract text
                    text = page.extract_text()
                    
                    # If no text found and OCR is enabled, try OCR
                    if not text and self.options.enable_ocr:
                        if not TESSERACT_AVAILABLE:
                            result.warnings.append(f"Page {i+1}: OCR not available, skipping scanned content")
                        else:
                            try:
                                text = self._ocr_page(page)
                            except Exception as e:
                                result.warnings.append(f"Page {i+1}: OCR failed - {str(e)}")
                    
                    if text:
                        page_text = self._clean_text(text)
                    
                    # Extract tables if enabled
                    if self.options.pdf_extract_tables:
                        try:
                            page_tables = page.extract_tables()
                            for table in page_tables:
                                if table and len(table) > 0:
                                    tables.append(table)
                                    # Add table markdown after the text
                                    table_md = self._table_to_markdown(table)
                                    if table_md:
                                        page_text += "\n\n" + table_md + "\n\n"
                        except Exception as e:
                            result.warnings.append(f"Page {i+1}: Table extraction failed - {str(e)}")
                    
                    if page_text:
                        content_parts.append(page_text)
                
                # Join all pages
                result.markdown = "\n\n".join(content_parts)
                result.tables = tables
                
                # Calculate word count
                if result.markdown:
                    result.word_count = len(result.markdown.split())
        
        except Exception as e:
            result.success = False
            result.errors.append(str(e))
            raise ConversionError(file_path, str(e))
        
        return result
    
    def _ocr_page(self, page) -> str:
        """Perform OCR on a PDF page"""
        if not TESSERACT_AVAILABLE:
            raise OCRNotAvailableError()
        
        # Convert page to image
        pil_image = page.to_image(resolution=150).original
        
        # Perform OCR
        text = pytesseract.image_to_string(
            pil_image,
            lang=self.options.ocr_language
        )
        
        return text
