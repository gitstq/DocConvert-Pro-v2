"""
Core data structures and options for DocConvert-Pro
"""

from dataclasses import dataclass, field
from typing import Optional, Dict, Any, List
from pathlib import Path
import json


@dataclass
class ConversionOptions:
    """Configuration options for document conversion"""
    
    # Output options
    preserve_images: bool = True
    image_output_dir: Optional[str] = None
    image_format: str = "png"
    
    # Text processing options
    preserve_line_breaks: bool = True
    detect_tables: bool = True
    extract_metadata: bool = True
    
    # OCR options (for images and scanned PDFs)
    enable_ocr: bool = False
    ocr_language: str = "eng"
    
    # Format-specific options
    pdf_extract_tables: bool = True
    excel_sheet_separator: str = "\n\n---\n\n"
    ppt_slide_separator: str = "\n\n---\n\n"
    html_remove_scripts: bool = True
    html_remove_styles: bool = True
    
    # Batch processing options
    recursive: bool = False
    file_pattern: str = "*"
    
    # Template options
    template: Optional[str] = None
    custom_headers: Dict[str, str] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert options to dictionary"""
        return {
            "preserve_images": self.preserve_images,
            "image_output_dir": self.image_output_dir,
            "image_format": self.image_format,
            "preserve_line_breaks": self.preserve_line_breaks,
            "detect_tables": self.detect_tables,
            "extract_metadata": self.extract_metadata,
            "enable_ocr": self.enable_ocr,
            "ocr_language": self.ocr_language,
            "pdf_extract_tables": self.pdf_extract_tables,
            "excel_sheet_separator": self.excel_sheet_separator,
            "ppt_slide_separator": self.ppt_slide_separator,
            "html_remove_scripts": self.html_remove_scripts,
            "html_remove_styles": self.html_remove_styles,
            "recursive": self.recursive,
            "file_pattern": self.file_pattern,
            "template": self.template,
            "custom_headers": self.custom_headers,
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "ConversionOptions":
        """Create options from dictionary"""
        return cls(**data)
    
    @classmethod
    def from_json(cls, json_str: str) -> "ConversionOptions":
        """Create options from JSON string"""
        return cls.from_dict(json.loads(json_str))


@dataclass
class ConversionResult:
    """Result of a document conversion"""
    
    # Input information
    source_path: str
    source_format: str
    
    # Output content
    markdown: str
    
    # Metadata
    title: Optional[str] = None
    author: Optional[str] = None
    creation_date: Optional[str] = None
    page_count: Optional[int] = None
    word_count: Optional[int] = None
    
    # Extracted resources
    images: List[str] = field(default_factory=list)
    tables: List[List[List[str]]] = field(default_factory=list)
    
    # Processing info
    success: bool = True
    warnings: List[str] = field(default_factory=list)
    errors: List[str] = field(default_factory=list)
    processing_time: float = 0.0
    
    def __post_init__(self):
        """Calculate word count if not provided"""
        if self.word_count is None and self.markdown:
            self.word_count = len(self.markdown.split())
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert result to dictionary"""
        return {
            "source_path": self.source_path,
            "source_format": self.source_format,
            "markdown": self.markdown,
            "title": self.title,
            "author": self.author,
            "creation_date": self.creation_date,
            "page_count": self.page_count,
            "word_count": self.word_count,
            "images": self.images,
            "tables": self.tables,
            "success": self.success,
            "warnings": self.warnings,
            "errors": self.errors,
            "processing_time": self.processing_time,
        }
    
    def save(self, output_path: str, include_metadata: bool = True):
        """Save conversion result to file"""
        output_path = Path(output_path)
        
        content = []
        
        # Add metadata header if requested
        if include_metadata:
            content.append("---")
            if self.title:
                content.append(f"title: {self.title}")
            if self.author:
                content.append(f"author: {self.author}")
            if self.creation_date:
                content.append(f"date: {self.creation_date}")
            content.append(f"source: {self.source_path}")
            content.append(f"format: {self.source_format}")
            if self.page_count:
                content.append(f"pages: {self.page_count}")
            content.append(f"words: {self.word_count}")
            content.append("---")
            content.append("")
        
        # Add main content
        content.append(self.markdown)
        
        # Write to file
        output_path.write_text("\n".join(content), encoding="utf-8")
    
    def __str__(self) -> str:
        """String representation of the result"""
        status = "✓" if self.success else "✗"
        return f"[{status}] {self.source_path} ({self.source_format}) - {self.word_count} words"
