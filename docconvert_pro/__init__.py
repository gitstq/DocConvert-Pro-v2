"""
DocConvert-Pro: Universal Document to Markdown Converter

A powerful Python library and CLI tool for converting various document formats
to clean, structured Markdown with zero external dependencies beyond Python libraries.

Supported formats:
- PDF (.pdf)
- Microsoft Word (.docx)
- Microsoft Excel (.xlsx, .xls)
- Microsoft PowerPoint (.pptx)
- HTML (.html, .htm)
- EPUB (.epub)
- Images with OCR (.png, .jpg, .jpeg, .gif, .bmp, .tiff)
- Text files (.txt, .csv, .json, .xml)
- Rich Text Format (.rtf)
"""

__version__ = "1.0.0"
__author__ = "DocConvert Team"
__license__ = "MIT"

from .converter import DocumentConverter
from .core import ConversionResult, ConversionOptions
from .exceptions import (
    DocConvertError,
    UnsupportedFormatError,
    ConversionError,
    FileNotFoundError,
    OCRNotAvailableError
)

__all__ = [
    "DocumentConverter",
    "ConversionResult",
    "ConversionOptions",
    "DocConvertError",
    "UnsupportedFormatError",
    "ConversionError",
    "FileNotFoundError",
    "OCRNotAvailableError",
]
