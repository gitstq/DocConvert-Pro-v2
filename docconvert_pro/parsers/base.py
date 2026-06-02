"""
Base parser class for all document parsers
"""

from abc import ABC, abstractmethod
from pathlib import Path
from typing import Optional
import os

from ..core import ConversionResult, ConversionOptions
from ..exceptions import FileNotFoundError as DocFileNotFoundError


class BaseParser(ABC):
    """Abstract base class for all document parsers"""
    
    # Supported file extensions (lowercase, without dot)
    SUPPORTED_EXTENSIONS = []
    
    def __init__(self, options: Optional[ConversionOptions] = None):
        """
        Initialize parser with options
        
        Args:
            options: Conversion options
        """
        self.options = options or ConversionOptions()
    
    def can_parse(self, file_path: str) -> bool:
        """
        Check if this parser can handle the given file
        
        Args:
            file_path: Path to the file
            
        Returns:
            True if the file format is supported
        """
        ext = Path(file_path).suffix.lower().lstrip('.')
        return ext in self.SUPPORTED_EXTENSIONS
    
    def validate_file(self, file_path: str) -> Path:
        """
        Validate that the file exists and is readable
        
        Args:
            file_path: Path to the file
            
        Returns:
            Path object for the file
            
        Raises:
            FileNotFoundError: If file doesn't exist
        """
        path = Path(file_path)
        if not path.exists():
            raise DocFileNotFoundError(file_path)
        if not path.is_file():
            raise DocFileNotFoundError(file_path)
        return path
    
    @abstractmethod
    def parse(self, file_path: str) -> ConversionResult:
        """
        Parse the document and convert to markdown
        
        Args:
            file_path: Path to the document file
            
        Returns:
            ConversionResult containing the markdown content and metadata
        """
        pass
    
    def _clean_text(self, text: str) -> str:
        """
        Clean and normalize extracted text
        
        Args:
            text: Raw text content
            
        Returns:
            Cleaned text
        """
        if not text:
            return ""
        
        # Remove null bytes
        text = text.replace('\x00', '')
        
        # Normalize line endings
        text = text.replace('\r\n', '\n').replace('\r', '\n')
        
        # Remove excessive blank lines
        while '\n\n\n' in text:
            text = text.replace('\n\n\n', '\n\n')
        
        # Strip leading/trailing whitespace
        text = text.strip()
        
        return text
    
    def _escape_markdown(self, text: str) -> str:
        """
        Escape special markdown characters
        
        Args:
            text: Text to escape
            
        Returns:
            Escaped text
        """
        # Characters that need escaping in markdown
        special_chars = ['\\', '`', '*', '_', '{', '}', '[', ']', '(', ')', '#', '+', '-', '.', '!', '|']
        
        for char in special_chars:
            text = text.replace(char, '\\' + char)
        
        return text
    
    def _table_to_markdown(self, table_data: list) -> str:
        """
        Convert table data to markdown table format
        
        Args:
            table_data: List of rows, each row is a list of cell values
            
        Returns:
            Markdown table string
        """
        if not table_data or len(table_data) < 1:
            return ""
        
        lines = []
        
        # Header row
        header = table_data[0]
        lines.append("| " + " | ".join(str(cell) for cell in header) + " |")
        
        # Separator
        lines.append("| " + " | ".join(["---"] * len(header)) + " |")
        
        # Data rows
        for row in table_data[1:]:
            # Pad row to match header length
            padded_row = row + [''] * (len(header) - len(row))
            lines.append("| " + " | ".join(str(cell) for cell in padded_row[:len(header)]) + " |")
        
        return "\n".join(lines)
