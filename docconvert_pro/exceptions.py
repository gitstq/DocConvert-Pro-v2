"""
Custom exceptions for DocConvert-Pro
"""


class DocConvertError(Exception):
    """Base exception for all DocConvert-Pro errors"""
    pass


class UnsupportedFormatError(DocConvertError):
    """Raised when the file format is not supported"""
    
    def __init__(self, file_path, supported_formats=None):
        self.file_path = file_path
        self.supported_formats = supported_formats or []
        ext = file_path.split('.')[-1].lower() if '.' in file_path else 'unknown'
        message = f"Unsupported file format: '.{ext}' for file '{file_path}'"
        if supported_formats:
            message += f". Supported formats: {', '.join(supported_formats)}"
        super().__init__(message)


class ConversionError(DocConvertError):
    """Raised when document conversion fails"""
    
    def __init__(self, file_path, reason=None):
        self.file_path = file_path
        self.reason = reason
        message = f"Failed to convert '{file_path}'"
        if reason:
            message += f": {reason}"
        super().__init__(message)


class FileNotFoundError(DocConvertError):
    """Raised when the input file does not exist"""
    
    def __init__(self, file_path):
        self.file_path = file_path
        super().__init__(f"File not found: '{file_path}'")


class OCRNotAvailableError(DocConvertError):
    """Raised when OCR is requested but dependencies are not installed"""
    
    def __init__(self, message=None):
        msg = message or "OCR functionality requires 'pytesseract' and 'Pillow'. Install with: pip install docconvert-pro[ocr]"
        super().__init__(msg)


class DirectoryNotFoundError(DocConvertError):
    """Raised when the input directory does not exist"""
    
    def __init__(self, dir_path):
        self.dir_path = dir_path
        super().__init__(f"Directory not found: '{dir_path}'")


class PermissionError(DocConvertError):
    """Raised when there are permission issues with file access"""
    
    def __init__(self, path, operation="access"):
        self.path = path
        self.operation = operation
        super().__init__(f"Permission denied: cannot {operation} '{path}'")
