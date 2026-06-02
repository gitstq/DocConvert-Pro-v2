"""
Microsoft PowerPoint document parser
"""

from pathlib import Path
from typing import Optional

try:
    from pptx import Presentation
    from pptx.util import Inches, Pt
    PPTX_AVAILABLE = True
except ImportError:
    PPTX_AVAILABLE = False

from .base import BaseParser
from ..core import ConversionResult, ConversionOptions
from ..exceptions import ConversionError


class PptxParser(BaseParser):
    """Parser for Microsoft PowerPoint documents (.pptx)"""
    
    SUPPORTED_EXTENSIONS = ['pptx']
    
    def __init__(self, options: Optional[ConversionOptions] = None):
        super().__init__(options)
        if not PPTX_AVAILABLE:
            raise ImportError(
                "PPTX parsing requires 'python-pptx'. Install with: pip install docconvert-pro[pptx]"
            )
    
    def parse(self, file_path: str) -> ConversionResult:
        """Parse PPTX and convert to markdown"""
        path = self.validate_file(file_path)
        
        result = ConversionResult(
            source_path=str(path),
            source_format="pptx",
            markdown=""
        )
        
        try:
            prs = Presentation(path)
            
            # Extract metadata
            if prs.core_properties:
                result.title = prs.core_properties.title
                result.author = prs.core_properties.author
                if prs.core_properties.created:
                    result.creation_date = prs.core_properties.created.isoformat()
            
            result.page_count = len(prs.slides)
            
            content_parts = []
            
            for slide_num, slide in enumerate(prs.slides, 1):
                slide_content = []
                
                # Add slide number as heading
                slide_content.append(f"## Slide {slide_num}")
                
                # Extract text from all shapes
                for shape in slide.shapes:
                    if hasattr(shape, "text") and shape.text.strip():
                        text = shape.text.strip()
                        
                        # Check if this looks like a title (usually first shape with text)
                        if not slide_content[1:] and len(text) < 100:
                            slide_content.append(f"### {text}")
                        else:
                            slide_content.append(text)
                    
                    # Handle tables
                    if shape.has_table:
                        table = shape.table
                        table_data = []
                        for row in table.rows:
                            row_data = [cell.text.strip() for cell in row.cells]
                            table_data.append(row_data)
                        
                        if table_data:
                            table_md = self._table_to_markdown(table_data)
                            if table_md:
                                slide_content.append(table_md)
                                result.tables.append(table_data)
                
                # Join slide content
                if len(slide_content) > 1:  # More than just the slide number
                    slide_text = "\n\n".join(slide_content)
                    content_parts.append(slide_text)
                
                # Add separator between slides
                if slide_num < len(prs.slides):
                    content_parts.append(self.options.ppt_slide_separator.strip())
            
            # Join all slides
            result.markdown = "\n\n".join(content_parts)
            result.markdown = self._clean_text(result.markdown)
            
            # Calculate word count
            if result.markdown:
                result.word_count = len(result.markdown.split())
        
        except Exception as e:
            result.success = False
            result.errors.append(str(e))
            raise ConversionError(file_path, str(e))
        
        return result
