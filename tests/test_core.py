"""
Tests for core functionality
"""

import unittest
from pathlib import Path
import tempfile
import json

from docconvert_pro.core import ConversionOptions, ConversionResult


class TestConversionOptions(unittest.TestCase):
    """Test ConversionOptions class"""
    
    def test_default_options(self):
        """Test default option values"""
        opts = ConversionOptions()
        self.assertTrue(opts.preserve_images)
        self.assertTrue(opts.detect_tables)
        self.assertFalse(opts.enable_ocr)
        self.assertEqual(opts.ocr_language, "eng")
    
    def test_custom_options(self):
        """Test custom option values"""
        opts = ConversionOptions(
            enable_ocr=True,
            ocr_language="chi_sim",
            preserve_images=False
        )
        self.assertTrue(opts.enable_ocr)
        self.assertEqual(opts.ocr_language, "chi_sim")
        self.assertFalse(opts.preserve_images)
    
    def test_to_dict(self):
        """Test conversion to dictionary"""
        opts = ConversionOptions(enable_ocr=True)
        data = opts.to_dict()
        self.assertIn("enable_ocr", data)
        self.assertTrue(data["enable_ocr"])
    
    def test_from_dict(self):
        """Test creation from dictionary"""
        data = {"enable_ocr": True, "ocr_language": "fra"}
        opts = ConversionOptions.from_dict(data)
        self.assertTrue(opts.enable_ocr)
        self.assertEqual(opts.ocr_language, "fra")


class TestConversionResult(unittest.TestCase):
    """Test ConversionResult class"""
    
    def test_basic_result(self):
        """Test basic result creation"""
        result = ConversionResult(
            source_path="test.pdf",
            source_format="pdf",
            markdown="# Test\n\nContent"
        )
        self.assertEqual(result.source_path, "test.pdf")
        self.assertEqual(result.source_format, "pdf")
        self.assertTrue(result.success)
        self.assertGreater(result.word_count, 0)
    
    def test_result_with_metadata(self):
        """Test result with metadata"""
        result = ConversionResult(
            source_path="test.docx",
            source_format="docx",
            markdown="Content",
            title="Test Document",
            author="John Doe",
            page_count=5
        )
        self.assertEqual(result.title, "Test Document")
        self.assertEqual(result.author, "John Doe")
        self.assertEqual(result.page_count, 5)
    
    def test_save_to_file(self):
        """Test saving result to file"""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.md', delete=False) as f:
            temp_path = f.name
        
        try:
            result = ConversionResult(
                source_path="test.pdf",
                source_format="pdf",
                markdown="# Test Content",
                title="Test"
            )
            result.save(temp_path, include_metadata=True)
            
            # Read and verify
            content = Path(temp_path).read_text()
            self.assertIn("---", content)
            self.assertIn("title: Test", content)
            self.assertIn("# Test Content", content)
        finally:
            Path(temp_path).unlink(missing_ok=True)
    
    def test_result_str(self):
        """Test string representation"""
        result = ConversionResult(
            source_path="test.pdf",
            source_format="pdf",
            markdown="Hello world"
        )
        result_str = str(result)
        self.assertIn("test.pdf", result_str)
        self.assertIn("pdf", result_str)


if __name__ == '__main__':
    unittest.main()
