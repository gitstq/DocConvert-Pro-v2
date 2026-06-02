"""
HTML document parser
"""

from pathlib import Path
from typing import Optional
import re

try:
    from bs4 import BeautifulSoup
    BS4_AVAILABLE = True
except ImportError:
    BS4_AVAILABLE = False

from .base import BaseParser
from ..core import ConversionResult, ConversionOptions
from ..exceptions import ConversionError


class HTMLParser(BaseParser):
    """Parser for HTML documents (.html, .htm)"""
    
    SUPPORTED_EXTENSIONS = ['html', 'htm']
    
    def __init__(self, options: Optional[ConversionOptions] = None):
        super().__init__(options)
        if not BS4_AVAILABLE:
            raise ImportError(
                "HTML parsing requires 'beautifulsoup4'. Install with: pip install docconvert-pro[html]"
            )
    
    def parse(self, file_path: str) -> ConversionResult:
        """Parse HTML and convert to markdown"""
        path = self.validate_file(file_path)
        
        result = ConversionResult(
            source_path=str(path),
            source_format="html",
            markdown=""
        )
        
        try:
            html_content = path.read_text(encoding='utf-8')
            
            soup = BeautifulSoup(html_content, 'html.parser')
            
            # Extract title
            title_tag = soup.find('title')
            if title_tag:
                result.title = title_tag.get_text().strip()
            
            # Extract metadata
            meta_author = soup.find('meta', attrs={'name': 'author'})
            if meta_author:
                result.author = meta_author.get('content')
            
            # Remove unwanted elements
            if self.options.html_remove_scripts:
                for script in soup.find_all('script'):
                    script.decompose()
            
            if self.options.html_remove_styles:
                for style in soup.find_all('style'):
                    style.decompose()
            
            # Remove navigation, footer, header (common non-content elements)
            for tag in soup.find_all(['nav', 'footer', 'header', 'aside']):
                tag.decompose()
            
            # Convert to markdown
            markdown = self._convert_to_markdown(soup)
            result.markdown = self._clean_text(markdown)
            
            # Calculate word count
            if result.markdown:
                result.word_count = len(result.markdown.split())
        
        except Exception as e:
            result.success = False
            result.errors.append(str(e))
            raise ConversionError(file_path, str(e))
        
        return result
    
    def _convert_to_markdown(self, soup) -> str:
        """Convert BeautifulSoup object to markdown"""
        content_parts = []
        
        # Find main content area or use body
        main_content = soup.find('main') or soup.find('article') or soup.find('body') or soup
        
        for element in main_content.descendants:
            if element.name is None:
                continue
            
            text = self._get_element_markdown(element)
            if text:
                content_parts.append(text)
        
        return "\n\n".join(content_parts)
    
    def _get_element_markdown(self, element) -> str:
        """Convert a single HTML element to markdown"""
        if element.name is None:
            return ""
        
        # Get text content
        text = element.get_text().strip()
        if not text:
            return ""
        
        # Handle different elements
        if element.name in ['h1']:
            return f"# {text}"
        elif element.name in ['h2']:
            return f"## {text}"
        elif element.name in ['h3']:
            return f"### {text}"
        elif element.name in ['h4']:
            return f"#### {text}"
        elif element.name in ['h5']:
            return f"##### {text}"
        elif element.name in ['h6']:
            return f"###### {text}"
        
        elif element.name == 'p':
            return text
        
        elif element.name in ['strong', 'b']:
            return f"**{text}**"
        
        elif element.name in ['em', 'i']:
            return f"*{text}*"
        
        elif element.name == 'a':
            href = element.get('href', '')
            return f"[{text}]({href})"
        
        elif element.name == 'img':
            src = element.get('src', '')
            alt = element.get('alt', '')
            return f"![{alt}]({src})"
        
        elif element.name == 'code':
            return f"`{text}`"
        
        elif element.name == 'pre':
            return f"```\n{text}\n```"
        
        elif element.name == 'blockquote':
            lines = text.split('\n')
            quoted_lines = [f"> {line}" for line in lines if line.strip()]
            return '\n'.join(quoted_lines)
        
        elif element.name in ['ul', 'ol']:
            items = []
            for i, li in enumerate(element.find_all('li', recursive=False), 1):
                li_text = li.get_text().strip()
                if element.name == 'ul':
                    items.append(f"- {li_text}")
                else:
                    items.append(f"{i}. {li_text}")
            return '\n'.join(items)
        
        elif element.name == 'br':
            return "\n"
        
        elif element.name == 'hr':
            return "---"
        
        elif element.name == 'table':
            return self._convert_table(element)
        
        return ""
    
    def _convert_table(self, table) -> str:
        """Convert HTML table to markdown"""
        rows = []
        
        # Get header row
        thead = table.find('thead')
        if thead:
            header_row = thead.find('tr')
            if header_row:
                header_cells = [th.get_text().strip() for th in header_row.find_all(['th', 'td'])]
                rows.append(header_cells)
        
        # Get body rows
        tbody = table.find('tbody') or table
        for tr in tbody.find_all('tr'):
            cells = [td.get_text().strip() for td in tr.find_all(['td', 'th'])]
            if cells:
                rows.append(cells)
        
        if rows:
            return self._table_to_markdown(rows)
        
        return ""
