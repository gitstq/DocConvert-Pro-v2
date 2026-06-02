"""
Microsoft Word document parser
"""

from pathlib import Path
from typing import Optional
import re

try:
    from docx import Document
    from docx.shared import Pt
    DOCX_AVAILABLE = True
except ImportError:
    DOCX_AVAILABLE = False

from .base import BaseParser
from ..core import ConversionResult, ConversionOptions
from ..exceptions import ConversionError


class DocxParser(BaseParser):
    """Parser for Microsoft Word documents (.docx)"""
    
    SUPPORTED_EXTENSIONS = ['docx']
    
    def __init__(self, options: Optional[ConversionOptions] = None):
        super().__init__(options)
        if not DOCX_AVAILABLE:
            raise ImportError(
                "DOCX parsing requires 'python-docx'. Install with: pip install docconvert-pro[docx]"
            )
    
    def parse(self, file_path: str) -> ConversionResult:
        """Parse DOCX and convert to markdown"""
        path = self.validate_file(file_path)
        
        result = ConversionResult(
            source_path=str(path),
            source_format="docx",
            markdown=""
        )
        
        try:
            doc = Document(path)
            
            # Extract metadata
            if doc.core_properties:
                result.title = doc.core_properties.title
                result.author = doc.core_properties.author
                if doc.core_properties.created:
                    result.creation_date = doc.core_properties.created.isoformat()
            
            content_parts = []
            
            # Process paragraphs
            for para in doc.paragraphs:
                text = para.text.strip()
                if not text:
                    continue
                
                # Determine heading level from style
                style_name = para.style.name.lower() if para.style else ""
                
                if 'heading 1' in style_name or style_name == 'title':
                    content_parts.append(f"# {text}")
                elif 'heading 2' in style_name:
                    content_parts.append(f"## {text}")
                elif 'heading 3' in style_name:
                    content_parts.append(f"### {text}")
                elif 'heading 4' in style_name:
                    content_parts.append(f"#### {text}")
                elif 'heading 5' in style_name:
                    content_parts.append(f"##### {text}")
                elif 'heading 6' in style_name:
                    content_parts.append(f"###### {text}")
                else:
                    # Regular paragraph
                    # Check for bold/italic
                    para_text = self._process_inline_formatting(para)
                    content_parts.append(para_text)
            
            # Process tables
            for table in doc.tables:
                table_data = []
                for row in table.rows:
                    row_data = [cell.text.strip() for cell in row.cells]
                    table_data.append(row_data)
                
                if table_data:
                    table_md = self._table_to_markdown(table_data)
                    if table_md:
                        content_parts.append(table_md)
                        result.tables.append(table_data)
            
            # Join content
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
    
    def _process_inline_formatting(self, paragraph) -> str:
        """Process inline formatting (bold, italic) in a paragraph"""
        text_parts = []
        
        for run in paragraph.runs:
            run_text = run.text
            if not run_text:
                continue
            
            # Apply formatting
            if run.bold and run.italic:
                run_text = f"***{run_text}***"
            elif run.bold:
                run_text = f"**{run_text}**"
            elif run.italic:
                run_text = f"*{run_text}*"
            
            if run.underline:
                run_text = f"<u>{run_text}</u>"
            
            text_parts.append(run_text)
        
        return "".join(text_parts)
