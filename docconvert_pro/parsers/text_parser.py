"""
Plain text and other simple format parsers
"""

from pathlib import Path
from typing import Optional
import json
import csv
import xml.etree.ElementTree as ET
from io import StringIO

from .base import BaseParser
from ..core import ConversionResult, ConversionOptions
from ..exceptions import ConversionError


class TextParser(BaseParser):
    """Parser for plain text and simple formats (.txt, .csv, .json, .xml, .rtf)"""
    
    SUPPORTED_EXTENSIONS = ['txt', 'csv', 'json', 'xml', 'rtf', 'md']
    
    def parse(self, file_path: str) -> ConversionResult:
        """Parse text file and convert to markdown"""
        path = self.validate_file(file_path)
        ext = path.suffix.lower().lstrip('.')
        
        result = ConversionResult(
            source_path=str(path),
            source_format=ext,
            markdown=""
        )
        
        try:
            if ext == 'txt' or ext == 'md':
                result.markdown = self._parse_txt(path)
            elif ext == 'csv':
                result.markdown = self._parse_csv(path)
            elif ext == 'json':
                result.markdown = self._parse_json(path)
            elif ext == 'xml':
                result.markdown = self._parse_xml(path)
            elif ext == 'rtf':
                result.markdown = self._parse_rtf(path)
            
            # Calculate word count
            if result.markdown:
                result.word_count = len(result.markdown.split())
        
        except Exception as e:
            result.success = False
            result.errors.append(str(e))
            raise ConversionError(file_path, str(e))
        
        return result
    
    def _parse_txt(self, path: Path) -> str:
        """Parse plain text file"""
        content = path.read_text(encoding='utf-8', errors='ignore')
        return self._clean_text(content)
    
    def _parse_csv(self, path: Path) -> str:
        """Parse CSV file to markdown table"""
        content = path.read_text(encoding='utf-8', errors='ignore')
        
        # Detect delimiter
        sample = content[:1024]
        delimiter = ','
        if '\t' in sample:
            delimiter = '\t'
        elif ';' in sample:
            delimiter = ';'
        
        rows = []
        reader = csv.reader(StringIO(content), delimiter=delimiter)
        for row in reader:
            if any(cell.strip() for cell in row):
                rows.append(row)
        
        if rows:
            return self._table_to_markdown(rows)
        
        return ""
    
    def _parse_json(self, path: Path) -> str:
        """Parse JSON file to formatted markdown"""
        content = path.read_text(encoding='utf-8', errors='ignore')
        
        try:
            data = json.loads(content)
            
            # Format as pretty JSON in code block
            pretty_json = json.dumps(data, indent=2, ensure_ascii=False)
            return f"```json\n{pretty_json}\n```"
        
        except json.JSONDecodeError:
            # If not valid JSON, return as plain text
            return self._clean_text(content)
    
    def _parse_xml(self, path: Path) -> str:
        """Parse XML file to markdown"""
        content = path.read_text(encoding='utf-8', errors='ignore')
        
        try:
            root = ET.fromstring(content)
            
            # Convert XML to readable format
            lines = []
            lines.append(f"# XML Document: {root.tag}")
            lines.append("")
            
            def process_element(element, indent=0):
                prefix = "  " * indent
                
                # Element tag
                lines.append(f"{prefix}- **{element.tag}**")
                
                # Attributes
                if element.attrib:
                    for key, value in element.attrib.items():
                        lines.append(f"{prefix}  - @{key}: {value}")
                
                # Text content
                if element.text and element.text.strip():
                    lines.append(f"{prefix}  - text: {element.text.strip()}")
                
                # Child elements
                for child in element:
                    process_element(child, indent + 1)
            
            process_element(root)
            
            return "\n".join(lines)
        
        except ET.ParseError:
            # If not valid XML, return as plain text
            return self._clean_text(content)
    
    def _parse_rtf(self, path: Path) -> str:
        """Parse RTF file to plain text"""
        content = path.read_text(encoding='utf-8', errors='ignore')
        
        # Simple RTF to text conversion
        # Remove RTF control words
        import re
        
        # Remove RTF header
        content = re.sub(r'\{\\rtf1[^}]*\}', '', content)
        
        # Remove control words
        content = re.sub(r'\\[a-z]+\-?\d*\s?', '', content)
        
        # Remove groups
        content = re.sub(r'\{([^}]*)\}', r'\1', content)
        
        # Replace escaped characters
        content = content.replace('\\{', '{')
        content = content.replace('\\}', '}')
        content = content.replace('\\\\', '\\')
        content = content.replace('\\par', '\n')
        content = content.replace('\\tab', '\t')
        content = content.replace('\\line', '\n')
        
        # Remove remaining control characters
        content = re.sub(r'\\[^\s]*', '', content)
        
        return self._clean_text(content)
