"""
Setup configuration for DocConvert-Pro
"""

from setuptools import setup, find_packages
import os

# Read README
readme_path = os.path.join(os.path.dirname(__file__), 'README.md')
if os.path.exists(readme_path):
    with open(readme_path, 'r', encoding='utf-8') as f:
        long_description = f.read()
else:
    long_description = "DocConvert-Pro: Universal Document to Markdown Converter"

# Read requirements
def read_requirements(filename):
    requirements = []
    if os.path.exists(filename):
        with open(filename, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#'):
                    requirements.append(line)
    return requirements

requirements = read_requirements('requirements.txt')

# Separate core and optional dependencies
CORE_DEPS = []
PDF_DEPS = ['pdfplumber>=0.10.0']
DOCX_DEPS = ['python-docx>=0.8.11']
EXCEL_DEPS = ['openpyxl>=3.0.0', 'xlrd>=2.0.0']
PPTX_DEPS = ['python-pptx>=0.6.21']
HTML_DEPS = ['beautifulsoup4>=4.9.0']
OCR_DEPS = ['pytesseract>=0.3.10', 'Pillow>=9.0.0']

DEV_DEPS = ['pytest>=7.0.0', 'pytest-cov>=4.0.0', 'black>=22.0.0', 'flake8>=5.0.0', 'mypy>=1.0.0']

setup(
    name='docconvert-pro',
    version='1.0.0',
    author='DocConvert Team',
    author_email='contact@docconvert.dev',
    description='Universal Document to Markdown Converter - Convert PDF, Word, Excel, PowerPoint, and more to clean Markdown',
    long_description=long_description,
    long_description_content_type='text/markdown',
    url='https://github.com/yourusername/docconvert-pro',
    packages=find_packages(),
    classifiers=[
        'Development Status :: 4 - Beta',
        'Intended Audience :: Developers',
        'Intended Audience :: End Users/Desktop',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
        'Topic :: Software Development :: Libraries :: Python Modules',
        'Topic :: Text Processing :: Markup',
        'Topic :: Utilities',
    ],
    python_requires='>=3.8',
    install_requires=CORE_DEPS,
    extras_require={
        'pdf': PDF_DEPS,
        'docx': DOCX_DEPS,
        'excel': EXCEL_DEPS,
        'pptx': PPTX_DEPS,
        'html': HTML_DEPS,
        'ocr': OCR_DEPS,
        'all': PDF_DEPS + DOCX_DEPS + EXCEL_DEPS + PPTX_DEPS + HTML_DEPS + OCR_DEPS,
        'dev': DEV_DEPS,
    },
    entry_points={
        'console_scripts': [
            'docconvert=docconvert_pro.cli:main',
        ],
    },
    include_package_data=True,
    zip_safe=False,
    keywords='markdown converter pdf docx excel powerpoint html ocr document',
    project_urls={
        'Bug Reports': 'https://github.com/yourusername/docconvert-pro/issues',
        'Source': 'https://github.com/yourusername/docconvert-pro',
        'Documentation': 'https://github.com/yourusername/docconvert-pro#readme',
    },
)
