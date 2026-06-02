"""
Command-line interface for DocConvert-Pro
"""

import argparse
import sys
import os
from pathlib import Path
from typing import List, Optional

from . import __version__
from .converter import DocumentConverter
from .core import ConversionOptions
from .exceptions import DocConvertError


def create_parser() -> argparse.ArgumentParser:
    """Create the argument parser"""
    parser = argparse.ArgumentParser(
        prog='docconvert',
        description='DocConvert-Pro: Universal Document to Markdown Converter',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  docconvert document.pdf                    # Convert PDF to stdout
  docconvert document.pdf -o output.md       # Convert PDF to file
  docconvert *.pdf -o ./output/              # Batch convert PDFs
  docconvert ./docs/ -r -o ./markdown/       # Convert directory recursively
  docconvert image.png --ocr                 # Convert image with OCR
  docconvert file.pdf --no-tables            # Convert without table extraction
        """
    )
    
    parser.add_argument(
        'input',
        nargs='+',
        help='Input file(s) or directory to convert'
    )
    
    parser.add_argument(
        '-o', '--output',
        help='Output file or directory (default: stdout)'
    )
    
    parser.add_argument(
        '-r', '--recursive',
        action='store_true',
        help='Process directories recursively'
    )
    
    parser.add_argument(
        '--pattern',
        default='*',
        help='File pattern for directory processing (default: *)'
    )
    
    parser.add_argument(
        '--ocr',
        action='store_true',
        help='Enable OCR for images and scanned PDFs'
    )
    
    parser.add_argument(
        '--ocr-lang',
        default='eng',
        help='OCR language (default: eng)'
    )
    
    parser.add_argument(
        '--no-tables',
        action='store_true',
        help='Disable table extraction'
    )
    
    parser.add_argument(
        '--no-metadata',
        action='store_true',
        help='Do not include metadata header in output'
    )
    
    parser.add_argument(
        '--preserve-images',
        action='store_true',
        default=True,
        help='Preserve images from documents'
    )
    
    parser.add_argument(
        '-v', '--version',
        action='version',
        version=f'DocConvert-Pro {__version__}'
    )
    
    parser.add_argument(
        '--list-formats',
        action='store_true',
        help='List supported file formats'
    )
    
    parser.add_argument(
        '-q', '--quiet',
        action='store_true',
        help='Suppress non-error output'
    )
    
    return parser


def list_formats(converter: DocumentConverter):
    """Print supported formats"""
    formats = converter.get_supported_formats()
    print("Supported file formats:")
    for fmt in formats:
        name = converter.FORMAT_NAMES.get(fmt, fmt.upper())
        print(f"  .{fmt:<10} - {name}")


def convert_single_file(
    converter: DocumentConverter,
    input_path: str,
    output_path: Optional[str],
    options: ConversionOptions,
    include_metadata: bool,
    quiet: bool
) -> bool:
    """Convert a single file"""
    try:
        result = converter.convert(input_path, options)
        
        if output_path:
            # Save to file
            result.save(output_path, include_metadata=include_metadata)
            if not quiet:
                print(f"✓ Converted: {input_path} -> {output_path}")
        else:
            # Print to stdout
            print(result.markdown)
        
        # Print warnings if any
        if result.warnings and not quiet:
            for warning in result.warnings:
                print(f"  ⚠ Warning: {warning}", file=sys.stderr)
        
        return result.success
    
    except DocConvertError as e:
        print(f"✗ Error converting {input_path}: {e}", file=sys.stderr)
        return False
    except Exception as e:
        print(f"✗ Unexpected error: {e}", file=sys.stderr)
        return False


def convert_batch(
    converter: DocumentConverter,
    input_paths: List[str],
    output_dir: Optional[str],
    options: ConversionOptions,
    include_metadata: bool,
    quiet: bool
) -> tuple:
    """Convert multiple files"""
    success_count = 0
    fail_count = 0
    
    for input_path in input_paths:
        # Determine output path
        if output_dir:
            input_name = Path(input_path).stem
            output_path = os.path.join(output_dir, f"{input_name}.md")
        else:
            output_path = None
        
        if convert_single_file(
            converter, input_path, output_path, options,
            include_metadata, quiet
        ):
            success_count += 1
        else:
            fail_count += 1
    
    return success_count, fail_count


def main(args: Optional[List[str]] = None) -> int:
    """Main entry point"""
    parser = create_parser()
    parsed_args = parser.parse_args(args)
    
    # Create converter
    converter = DocumentConverter()
    
    # List formats if requested
    if parsed_args.list_formats:
        list_formats(converter)
        return 0
    
    # Build options
    options = ConversionOptions(
        enable_ocr=parsed_args.ocr,
        ocr_language=parsed_args.ocr_lang,
        pdf_extract_tables=not parsed_args.no_tables,
        preserve_images=parsed_args.preserve_images,
        recursive=parsed_args.recursive,
        file_pattern=parsed_args.pattern,
    )
    
    # Update converter with options
    converter = DocumentConverter(options)
    
    # Process inputs
    input_paths = []
    for input_arg in parsed_args.input:
        path = Path(input_arg)
        
        if path.is_dir():
            # Directory - find all supported files
            if parsed_args.recursive:
                files = list(path.rglob(parsed_args.pattern))
            else:
                files = list(path.glob(parsed_args.pattern))
            
            for f in files:
                if f.is_file() and converter.is_supported(str(f)):
                    input_paths.append(str(f))
        elif path.is_file():
            input_paths.append(str(path))
        else:
            # Try glob pattern
            import glob
            matched = glob.glob(input_arg)
            input_paths.extend(matched)
    
    if not input_paths:
        print("No valid input files found.", file=sys.stderr)
        return 1
    
    # Create output directory if needed
    if parsed_args.output:
        output_path = Path(parsed_args.output)
        if len(input_paths) > 1 or output_path.suffix == '':
            # Multiple inputs or directory output
            output_path.mkdir(parents=True, exist_ok=True)
            output_dir = str(output_path)
        else:
            output_dir = None
    else:
        output_dir = None
    
    # Convert files
    success_count, fail_count = convert_batch(
        converter,
        input_paths,
        output_dir,
        options,
        include_metadata=not parsed_args.no_metadata,
        quiet=parsed_args.quiet
    )
    
    # Print summary
    if not parsed_args.quiet:
        print(f"\nConversion complete: {success_count} succeeded, {fail_count} failed")
    
    return 0 if fail_count == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
