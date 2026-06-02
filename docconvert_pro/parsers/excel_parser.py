"""
Microsoft Excel document parser
"""

from pathlib import Path
from typing import Optional

try:
    from openpyxl import load_workbook
    OPENPYXL_AVAILABLE = True
except ImportError:
    OPENPYXL_AVAILABLE = False

try:
    import xlrd
    XLRD_AVAILABLE = True
except ImportError:
    XLRD_AVAILABLE = False

from .base import BaseParser
from ..core import ConversionResult, ConversionOptions
from ..exceptions import ConversionError


class ExcelParser(BaseParser):
    """Parser for Microsoft Excel documents (.xlsx, .xls)"""
    
    SUPPORTED_EXTENSIONS = ['xlsx', 'xls']
    
    def __init__(self, options: Optional[ConversionOptions] = None):
        super().__init__(options)
    
    def parse(self, file_path: str) -> ConversionResult:
        """Parse Excel and convert to markdown"""
        path = self.validate_file(file_path)
        ext = path.suffix.lower()
        
        result = ConversionResult(
            source_path=str(path),
            source_format=ext.lstrip('.'),
            markdown=""
        )
        
        try:
            if ext == '.xlsx':
                if not OPENPYXL_AVAILABLE:
                    raise ImportError(
                        "XLSX parsing requires 'openpyxl'. Install with: pip install docconvert-pro[excel]"
                    )
                result.markdown = self._parse_xlsx(path)
            elif ext == '.xls':
                if not XLRD_AVAILABLE:
                    raise ImportError(
                        "XLS parsing requires 'xlrd'. Install with: pip install docconvert-pro[excel]"
                    )
                result.markdown = self._parse_xls(path)
            
            # Calculate word count
            if result.markdown:
                result.word_count = len(result.markdown.split())
        
        except Exception as e:
            result.success = False
            result.errors.append(str(e))
            raise ConversionError(file_path, str(e))
        
        return result
    
    def _parse_xlsx(self, path: Path) -> str:
        """Parse .xlsx file using openpyxl"""
        wb = load_workbook(path, data_only=True)
        
        content_parts = []
        
        for sheet_name in wb.sheetnames:
            sheet = wb[sheet_name]
            
            # Add sheet name as heading
            content_parts.append(f"## Sheet: {sheet_name}")
            
            # Extract data
            sheet_data = []
            for row in sheet.iter_rows():
                row_data = []
                for cell in row:
                    value = cell.value
                    if value is not None:
                        row_data.append(str(value))
                    else:
                        row_data.append("")
                
                # Skip empty rows
                if any(cell for cell in row_data):
                    sheet_data.append(row_data)
            
            # Convert to markdown table if we have data
            if sheet_data:
                # Find the maximum row length
                max_cols = max(len(row) for row in sheet_data)
                
                # Pad all rows to the same length
                for row in sheet_data:
                    while len(row) < max_cols:
                        row.append("")
                
                table_md = self._table_to_markdown(sheet_data)
                if table_md:
                    content_parts.append(table_md)
            
            # Add separator between sheets
            content_parts.append(self.options.excel_sheet_separator.strip())
        
        return "\n\n".join(content_parts)
    
    def _parse_xls(self, path: Path) -> str:
        """Parse .xls file using xlrd"""
        wb = xlrd.open_workbook(path)
        
        content_parts = []
        
        for sheet_idx in range(wb.nsheets):
            sheet = wb.sheet_by_index(sheet_idx)
            
            # Add sheet name as heading
            content_parts.append(f"## Sheet: {sheet.name}")
            
            # Extract data
            sheet_data = []
            for row_idx in range(sheet.nrows):
                row_data = []
                for col_idx in range(sheet.ncols):
                    value = sheet.cell_value(row_idx, col_idx)
                    if value is not None:
                        row_data.append(str(value))
                    else:
                        row_data.append("")
                
                # Skip empty rows
                if any(cell for cell in row_data):
                    sheet_data.append(row_data)
            
            # Convert to markdown table
            if sheet_data:
                table_md = self._table_to_markdown(sheet_data)
                if table_md:
                    content_parts.append(table_md)
            
            # Add separator between sheets
            content_parts.append(self.options.excel_sheet_separator.strip())
        
        return "\n\n".join(content_parts)
