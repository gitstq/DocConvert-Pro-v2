"""
Tests for DocumentConverter
"""

import unittest
from pathlib import Path
import tempfile

from docconvert_pro.converter import DocumentConverter
from docconvert_pro.core import ConversionOptions
from docconvert_pro.exceptions import UnsupportedFormatError, FileNotFoundError


class TestDocumentConverter(unittest.TestCase):
    """Test DocumentConverter class"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.converter = DocumentConverter()
    
    def test_get_supported_formats(self):
        """Test getting supported formats"""
        formats = self.converter.get_supported_formats()
        self.assertIsInstance(formats, list)
        self.assertIn('pdf', formats)
        self.assertIn('docx', formats)
        self.assertIn('txt', formats)
    
    def test_is_supported(self):
        """Test format support check"""
        self.assertTrue(self.converter.is_supported("document.pdf"))
        self.assertTrue(self.converter.is_supported("document.docx"))
        self.assertTrue(self.converter.is_supported("document.txt"))
        self.assertFalse(self.converter.is_supported("document.xyz"))
    
    def test_convert_nonexistent_file(self):
        """Test converting a non-existent file"""
        with self.assertRaises(FileNotFoundError):
            self.converter.convert("/nonexistent/file.pdf")
    
    def test_convert_unsupported_format(self):
        """Test converting an unsupported format"""
        with tempfile.NamedTemporaryFile(suffix='.xyz', delete=False) as f:
            temp_path = f.name
        
        try:
            with self.assertRaises(UnsupportedFormatError):
                self.converter.convert(temp_path)
        finally:
            Path(temp_path).unlink(missing_ok=True)
    
    def test_convert_txt_file(self):
        """Test converting a text file"""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
            f.write("Hello World\n\nThis is a test.")
            temp_path = f.name
        
        try:
            result = self.converter.convert(temp_path)
            self.assertTrue(result.success)
            self.assertEqual(result.source_format, "txt")
            self.assertIn("Hello World", result.markdown)
        finally:
            Path(temp_path).unlink(missing_ok=True)
    
    def test_convert_batch(self):
        """Test batch conversion"""
        with tempfile.TemporaryDirectory() as tmpdir:
            # Create test files
            file1 = Path(tmpdir) / "test1.txt"
            file2 = Path(tmpdir) / "test2.txt"
            file1.write_text("Content 1")
            file2.write_text("Content 2")
            
            results = self.converter.convert_batch([str(file1), str(file2)])
            self.assertEqual(len(results), 2)
            self.assertTrue(all(r.success for r in results))
    
    def test_convert_directory(self):
        """Test directory conversion"""
        with tempfile.TemporaryDirectory() as tmpdir:
            # Create test files
            file1 = Path(tmpdir) / "test1.txt"
            file2 = Path(tmpdir) / "test2.txt"
            file1.write_text("Content 1")
            file2.write_text("Content 2")
            
            results = self.converter.convert_directory(tmpdir, pattern="*.txt")
            self.assertEqual(len(results), 2)
    
    def test_convert_to_file(self):
        """Test converting and saving to file"""
        with tempfile.TemporaryDirectory() as tmpdir:
            input_file = Path(tmpdir) / "input.txt"
            output_file = Path(tmpdir) / "output.md"
            input_file.write_text("Test content")
            
            result = self.converter.convert_to_file(
                str(input_file),
                str(output_file),
                include_metadata=False
            )
            
            self.assertTrue(result.success)
            self.assertTrue(output_file.exists())
            content = output_file.read_text()
            self.assertIn("Test content", content)


if __name__ == '__main__':
    unittest.main()
