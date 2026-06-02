"""
Main document converter class
"""

from pathlib import Path
from typing import Optional, List, Union, Dict, Any
import time
import fnmatch

from .core import ConversionResult, ConversionOptions
from .exceptions import (
    UnsupportedFormatError,
    FileNotFoundError as DocFileNotFoundError,
    DirectoryNotFoundError,
    ConversionError
)
from .parsers import (
    PDFParser,
    DocxParser,
    ExcelParser,
    PptxParser,
    HTMLParser,
    ImageParser,
    TextParser
)


class DocumentConverter:
    """
    Universal document to markdown converter
    
    Supports multiple file formats including PDF, DOCX, XLSX, PPTX, HTML, images, and more.
    """
    
    # Mapping of extensions to format names
    FORMAT_NAMES = {
        'pdf': 'PDF Document',
        'docx': 'Microsoft Word',
        'xlsx': 'Microsoft Excel',
        'xls': 'Microsoft Excel (Legacy)',
        'pptx': 'Microsoft PowerPoint',
        'html': 'HTML Document',
        'htm': 'HTML Document',
        'txt': 'Plain Text',
        'csv': 'CSV File',
        'json': 'JSON File',
        'xml': 'XML File',
        'rtf': 'Rich Text Format',
        'md': 'Markdown',
        'png': 'PNG Image',
        'jpg': 'JPEG Image',
        'jpeg': 'JPEG Image',
        'gif': 'GIF Image',
        'bmp': 'BMP Image',
        'tiff': 'TIFF Image',
        'webp': 'WebP Image',
    }
    
    def __init__(self, options: Optional[ConversionOptions] = None):
        """
        Initialize the document converter
        
        Args:
            options: Default conversion options
        """
        self.options = options or ConversionOptions()
        self._parsers = self._initialize_parsers()
    
    def _initialize_parsers(self) -> Dict[str, Any]:
        """Initialize all available parsers"""
        parsers = {}
        
        # Initialize parsers that have their dependencies installed
        parser_classes = [
            ('pdf', PDFParser),
            ('docx', DocxParser),
            ('xlsx', ExcelParser),
            ('pptx', PptxParser),
            ('html', HTMLParser),
            ('image', ImageParser),
            ('text', TextParser),
        ]
        
        for name, parser_class in parser_classes:
            try:
                parsers[name] = parser_class(self.options)
            except ImportError:
                # Parser dependencies not installed, skip
                pass
        
        return parsers
    
    def get_supported_formats(self) -> List[str]:
        """Get list of supported file extensions"""
        formats = []
        for parser in self._parsers.values():
            formats.extend(parser.SUPPORTED_EXTENSIONS)
        return sorted(formats)
    
    def is_supported(self, file_path: str) -> bool:
        """
        Check if a file format is supported
        
        Args:
            file_path: Path to the file
            
        Returns:
            True if the format is supported
        """
        ext = Path(file_path).suffix.lower().lstrip('.')
        return ext in self.get_supported_formats()
    
    def convert(self, file_path: str, options: Optional[ConversionOptions] = None) -> ConversionResult:
        """
        Convert a single document to markdown
        
        Args:
            file_path: Path to the document file
            options: Conversion options (overrides default options)
            
        Returns:
            ConversionResult containing the markdown content
            
        Raises:
            FileNotFoundError: If the file doesn't exist
            UnsupportedFormatError: If the file format is not supported
            ConversionError: If conversion fails
        """
        path = Path(file_path)
        
        # Validate file exists
        if not path.exists():
            raise DocFileNotFoundError(file_path)
        
        # Get file extension
        ext = path.suffix.lower().lstrip('.')
        
        # Find appropriate parser
        parser = self._get_parser(ext)
        if parser is None:
            raise UnsupportedFormatError(
                file_path,
                supported_formats=self.get_supported_formats()
            )
        
        # Use provided options or default
        opts = options or self.options
        
        # Perform conversion
        start_time = time.time()
        
        try:
            result = parser.parse(str(path))
            result.processing_time = time.time() - start_time
            return result
        except ConversionError:
            raise
        except Exception as e:
            raise ConversionError(file_path, str(e))
    
    def convert_batch(
        self,
        file_paths: List[str],
        options: Optional[ConversionOptions] = None
    ) -> List[ConversionResult]:
        """
        Convert multiple documents to markdown
        
        Args:
            file_paths: List of paths to document files
            options: Conversion options
            
        Returns:
            List of ConversionResult objects
        """
        results = []
        for file_path in file_paths:
            try:
                result = self.convert(file_path, options)
                results.append(result)
            except Exception as e:
                # Create failed result
                result = ConversionResult(
                    source_path=file_path,
                    source_format="unknown",
                    markdown="",
                    success=False,
                    errors=[str(e)]
                )
                results.append(result)
        
        return results
    
    def convert_directory(
        self,
        directory: str,
        pattern: str = "*",
        recursive: bool = False,
        options: Optional[ConversionOptions] = None
    ) -> List[ConversionResult]:
        """
        Convert all supported documents in a directory
        
        Args:
            directory: Path to the directory
            pattern: File pattern to match (e.g., "*.pdf")
            recursive: Whether to search subdirectories
            options: Conversion options
            
        Returns:
            List of ConversionResult objects
        """
        dir_path = Path(directory)
        
        if not dir_path.exists():
            raise DirectoryNotFoundError(directory)
        
        if not dir_path.is_dir():
            raise DirectoryNotFoundError(directory)
        
        # Find all files
        if recursive:
            files = list(dir_path.rglob(pattern))
        else:
            files = list(dir_path.glob(pattern))
        
        # Filter to supported formats
        supported_files = [
            str(f) for f in files
            if f.is_file() and self.is_supported(str(f))
        ]
        
        return self.convert_batch(supported_files, options)
    
    def _get_parser(self, ext: str):
        """Get the appropriate parser for a file extension"""
        ext = ext.lower().lstrip('.')
        
        # Map extensions to parser names
        parser_map = {
            'pdf': 'pdf',
            'docx': 'docx',
            'xlsx': 'xlsx',
            'xls': 'xlsx',
            'pptx': 'pptx',
            'html': 'html',
            'htm': 'html',
            'txt': 'text',
            'csv': 'text',
            'json': 'text',
            'xml': 'text',
            'rtf': 'text',
            'md': 'text',
            'png': 'image',
            'jpg': 'image',
            'jpeg': 'image',
            'gif': 'image',
            'bmp': 'image',
            'tiff': 'image',
            'webp': 'image',
        }
        
        parser_name = parser_map.get(ext)
        if parser_name:
            return self._parsers.get(parser_name)
        
        return None
    
    def convert_to_file(
        self,
        file_path: str,
        output_path: str,
        options: Optional[ConversionOptions] = None,
        include_metadata: bool = True
    ) -> ConversionResult:
        """
        Convert a document and save to file
        
        Args:
            file_path: Path to the input document
            output_path: Path to the output markdown file
            options: Conversion options
            include_metadata: Whether to include metadata header
            
        Returns:
            ConversionResult
        """
        result = self.convert(file_path, options)
        result.save(output_path, include_metadata=include_metadata)
        return result
