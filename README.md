<div align="center">

# 📄 DocConvert-Pro

**Universal Document to Markdown Converter**

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![PyPI](https://img.shields.io/badge/PyPI-Coming%20Soon-orange.svg)]()

[English](#english) | [简体中文](#简体中文) | [繁體中文](#繁體中文)

</div>

---

<a name="english"></a>
## 🎉 Introduction

**DocConvert-Pro** is a powerful, lightweight Python library and CLI tool that converts various document formats into clean, structured Markdown. Inspired by Microsoft's markitdown but with broader format support and enhanced features.

### 🌟 Why DocConvert-Pro?

- **📚 More Formats**: Support for 15+ document formats including PDF, Word, Excel, PowerPoint, HTML, images, and more
- **🚀 Lightweight**: Pure Python implementation with minimal dependencies
- **🔧 Flexible**: Both CLI tool and Python API for easy integration
- **🌍 OCR Support**: Extract text from images and scanned PDFs
- **📦 Batch Processing**: Convert entire directories with one command
- **⚡ Fast**: Optimized for speed without compromising quality

---

## ✨ Core Features

| Feature | Description |
|---------|-------------|
| 📄 **PDF Support** | Extract text, tables, and metadata from PDF files |
| 📝 **Word Documents** | Convert DOCX with formatting preserved |
| 📊 **Excel Files** | Transform spreadsheets to markdown tables |
| 🎯 **PowerPoint** | Convert presentations with slide structure |
| 🌐 **HTML Pages** | Clean HTML to markdown conversion |
| 🖼️ **Image OCR** | Extract text from images using Tesseract |
| 📋 **Text Files** | Support TXT, CSV, JSON, XML, RTF |
| 🔍 **Table Detection** | Automatically detect and format tables |
| 🌏 **Multi-language** | OCR support for 100+ languages |
| 🛠️ **CLI + API** | Use as command-line tool or Python library |

---

## 🚀 Quick Start

### Installation

```bash
# Install with all features
pip install docconvert-pro[all]

# Or install with specific features
pip install docconvert-pro[pdf]        # PDF support
pip install docconvert-pro[docx]       # Word support
pip install docconvert-pro[excel]      # Excel support
pip install docconvert-pro[pptx]       # PowerPoint support
pip install docconvert-pro[html]       # HTML support
pip install docconvert-pro[ocr]        # OCR support
```

### Command Line Usage

```bash
# Convert a single file
docconvert document.pdf -o output.md

# Convert with OCR
docconvert scanned.pdf --ocr -o output.md

# Batch convert files
docconvert *.pdf -o ./markdown/

# Convert directory recursively
docconvert ./documents/ -r -o ./output/

# List supported formats
docconvert --list-formats
```

### Python API Usage

```python
from docconvert_pro import DocumentConverter

# Create converter
converter = DocumentConverter()

# Convert a file
result = converter.convert("document.pdf")
print(result.markdown)

# Convert with options
from docconvert_pro.core import ConversionOptions

options = ConversionOptions(
    enable_ocr=True,
    ocr_language="eng",
    detect_tables=True
)
result = converter.convert("document.pdf", options)

# Batch conversion
results = converter.convert_batch(["file1.pdf", "file2.docx"])

# Directory conversion
results = converter.convert_directory("./docs/", recursive=True)
```

---

## 📖 Detailed Usage Guide

### Supported Formats

| Format | Extension | Features |
|--------|-----------|----------|
| PDF | `.pdf` | Text, tables, metadata, OCR |
| Word | `.docx` | Text, tables, headings, formatting |
| Excel | `.xlsx`, `.xls` | All sheets, tables |
| PowerPoint | `.pptx` | Slides, text, tables |
| HTML | `.html`, `.htm` | Clean conversion, link preservation |
| Text | `.txt` | Full support |
| CSV | `.csv` | Table conversion |
| JSON | `.json` | Formatted code block |
| XML | `.xml` | Structured conversion |
| RTF | `.rtf` | Text extraction |
| Images | `.png`, `.jpg`, etc. | OCR text extraction |

### Advanced Options

```python
from docconvert_pro.core import ConversionOptions

options = ConversionOptions(
    # OCR settings
    enable_ocr=True,
    ocr_language="chi_sim+eng",  # Chinese + English
    
    # Table settings
    detect_tables=True,
    pdf_extract_tables=True,
    
    # Image settings
    preserve_images=True,
    image_output_dir="./images",
    
    # Processing settings
    preserve_line_breaks=True,
    extract_metadata=True,
    
    # HTML settings
    html_remove_scripts=True,
    html_remove_styles=True,
)
```

---

## 💡 Design Philosophy

### Why We Built This

Existing document conversion tools often:
- Require complex dependencies or external services
- Support limited formats
- Lose formatting during conversion
- Are difficult to integrate into workflows

**DocConvert-Pro** solves these problems by providing:
- **Zero external dependencies** (pure Python libraries)
- **Comprehensive format support** (15+ formats)
- **Format preservation** (tables, headings, links)
- **Easy integration** (CLI + Python API)

### Architecture

```
DocConvert-Pro
├── parsers/           # Format-specific parsers
│   ├── pdf_parser.py
│   ├── docx_parser.py
│   ├── excel_parser.py
│   ├── pptx_parser.py
│   ├── html_parser.py
│   ├── image_parser.py
│   └── text_parser.py
├── converter.py       # Main converter class
├── cli.py            # Command-line interface
└── core.py           # Data structures & options
```

---

## 📦 Development & Deployment

### Setup Development Environment

```bash
# Clone repository
git clone https://github.com/gitstq/DocConvert-Pro-v2.git
cd DocConvert-Pro-v2

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
pip install -e ".[all]"

# Run tests
pytest tests/ -v
```

### Building from Source

```bash
# Build package
python -m build

# Install locally
pip install dist/docconvert_pro-1.0.0-py3-none-any.whl
```

---

## 🤝 Contributing

We welcome contributions! Please follow these guidelines:

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/amazing-feature`)
3. **Commit** your changes (`git commit -m 'feat: Add amazing feature'`)
4. **Push** to the branch (`git push origin feature/amazing-feature`)
5. **Open** a Pull Request

### Commit Message Convention

- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation changes
- `refactor:` Code refactoring
- `test:` Test changes
- `chore:` Build/tooling changes

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

<a name="简体中文"></a>
## 🎉 项目介绍

**DocConvert-Pro** 是一个功能强大、轻量级的 Python 库和 CLI 工具，可将各种文档格式转换为干净、结构化的 Markdown。灵感来自 Microsoft 的 markitdown，但支持更广泛的格式和增强功能。

### 🌟 为什么选择 DocConvert-Pro？

- **📚 更多格式**：支持 15+ 种文档格式，包括 PDF、Word、Excel、PowerPoint、HTML、图片等
- **🚀 轻量级**：纯 Python 实现，依赖最少
- **🔧 灵活**：CLI 工具和 Python API 双重支持
- **🌍 OCR 支持**：从图片和扫描 PDF 中提取文字
- **📦 批量处理**：一键转换整个目录
- **⚡ 快速**：速度优化，不牺牲质量

---

## ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 📄 **PDF 支持** | 从 PDF 文件中提取文本、表格和元数据 |
| 📝 **Word 文档** | 保留格式转换 DOCX |
| 📊 **Excel 文件** | 将电子表格转换为 Markdown 表格 |
| 🎯 **PowerPoint** | 保留幻灯片结构转换演示文稿 |
| 🌐 **HTML 页面** | 干净的 HTML 到 Markdown 转换 |
| 🖼️ **图片 OCR** | 使用 Tesseract 从图片中提取文字 |
| 📋 **文本文件** | 支持 TXT、CSV、JSON、XML、RTF |
| 🔍 **表格检测** | 自动检测并格式化表格 |
| 🌏 **多语言** | 支持 100+ 种语言的 OCR |
| 🛠️ **CLI + API** | 可作为命令行工具或 Python 库使用 |

---

## 🚀 快速开始

### 安装

```bash
# 安装全部功能
pip install docconvert-pro[all]

# 或按需安装特定功能
pip install docconvert-pro[pdf]        # PDF 支持
pip install docconvert-pro[docx]       # Word 支持
pip install docconvert-pro[excel]      # Excel 支持
pip install docconvert-pro[pptx]       # PowerPoint 支持
pip install docconvert-pro[html]       # HTML 支持
pip install docconvert-pro[ocr]        # OCR 支持
```

### 命令行使用

```bash
# 转换单个文件
docconvert document.pdf -o output.md

# 使用 OCR 转换
docconvert scanned.pdf --ocr -o output.md

# 批量转换文件
docconvert *.pdf -o ./markdown/

# 递归转换目录
docconvert ./documents/ -r -o ./output/

# 列出支持的格式
docconvert --list-formats
```

### Python API 使用

```python
from docconvert_pro import DocumentConverter

# 创建转换器
converter = DocumentConverter()

# 转换文件
result = converter.convert("document.pdf")
print(result.markdown)

# 使用选项转换
from docconvert_pro.core import ConversionOptions

options = ConversionOptions(
    enable_ocr=True,
    ocr_language="chi_sim",  # 简体中文
    detect_tables=True
)
result = converter.convert("document.pdf", options)

# 批量转换
results = converter.convert_batch(["file1.pdf", "file2.docx"])

# 目录转换
results = converter.convert_directory("./docs/", recursive=True)
```

---

## 📖 详细使用指南

### 支持的格式

| 格式 | 扩展名 | 特性 |
|------|--------|------|
| PDF | `.pdf` | 文本、表格、元数据、OCR |
| Word | `.docx` | 文本、表格、标题、格式 |
| Excel | `.xlsx`, `.xls` | 所有工作表、表格 |
| PowerPoint | `.pptx` | 幻灯片、文本、表格 |
| HTML | `.html`, `.htm` | 干净转换、链接保留 |
| 文本 | `.txt` | 完全支持 |
| CSV | `.csv` | 表格转换 |
| JSON | `.json` | 格式化代码块 |
| XML | `.xml` | 结构化转换 |
| RTF | `.rtf` | 文本提取 |
| 图片 | `.png`, `.jpg` 等 | OCR 文本提取 |

### 高级选项

```python
from docconvert_pro.core import ConversionOptions

options = ConversionOptions(
    # OCR 设置
    enable_ocr=True,
    ocr_language="chi_sim+eng",  # 中文 + 英文
    
    # 表格设置
    detect_tables=True,
    pdf_extract_tables=True,
    
    # 图片设置
    preserve_images=True,
    image_output_dir="./images",
    
    # 处理设置
    preserve_line_breaks=True,
    extract_metadata=True,
    
    # HTML 设置
    html_remove_scripts=True,
    html_remove_styles=True,
)
```

---

## 💡 设计理念

### 我们为什么开发这个工具

现有的文档转换工具通常：
- 需要复杂的依赖或外部服务
- 支持的格式有限
- 转换过程中丢失格式
- 难以集成到工作流中

**DocConvert-Pro** 通过以下方式解决这些问题：
- **零外部依赖**（纯 Python 库）
- **全面的格式支持**（15+ 种格式）
- **格式保留**（表格、标题、链接）
- **易于集成**（CLI + Python API）

---

## 📦 开发与部署

### 设置开发环境

```bash
# 克隆仓库
git clone https://github.com/gitstq/DocConvert-Pro-v2.git
cd DocConvert-Pro-v2

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt
pip install -e ".[all]"

# 运行测试
pytest tests/ -v
```

### 从源码构建

```bash
# 构建包
python -m build

# 本地安装
pip install dist/docconvert_pro-1.0.0-py3-none-any.whl
```

---

## 🤝 贡献指南

我们欢迎贡献！请遵循以下准则：

1. **Fork** 仓库
2. **创建** 功能分支 (`git checkout -b feature/amazing-feature`)
3. **提交** 更改 (`git commit -m 'feat: 添加 amazing 功能'`)
4. **推送** 到分支 (`git push origin feature/amazing-feature`)
5. **打开** Pull Request

### 提交信息规范

- `feat:` 新功能
- `fix:` Bug 修复
- `docs:` 文档更改
- `refactor:` 代码重构
- `test:` 测试更改
- `chore:` 构建/工具更改

---

## 📄 开源协议

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件。

---

<a name="繁體中文"></a>
## 🎉 專案介紹

**DocConvert-Pro** 是一個功能強大、輕量級的 Python 函式庫和 CLI 工具，可將各種文件格式轉換為乾淨、結構化的 Markdown。靈感來自 Microsoft 的 markitdown，但支援更廣泛的格式和增強功能。

### 🌟 為什麼選擇 DocConvert-Pro？

- **📚 更多格式**：支援 15+ 種文件格式，包括 PDF、Word、Excel、PowerPoint、HTML、圖片等
- **🚀 輕量級**：純 Python 實作，依賴最少
- **🔧 靈活**：CLI 工具和 Python API 雙重支援
- **🌍 OCR 支援**：從圖片和掃描 PDF 中提取文字
- **📦 批次處理**：一鍵轉換整個目錄
- **⚡ 快速**：速度最佳化，不犧牲品質

---

## ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 📄 **PDF 支援** | 從 PDF 檔案中提取文字、表格和元資料 |
| 📝 **Word 文件** | 保留格式轉換 DOCX |
| 📊 **Excel 檔案** | 將電子表格轉換為 Markdown 表格 |
| 🎯 **PowerPoint** | 保留幻燈片結構轉換簡報 |
| 🌐 **HTML 頁面** | 乾淨的 HTML 到 Markdown 轉換 |
| 🖼️ **圖片 OCR** | 使用 Tesseract 從圖片中提取文字 |
| 📋 **文字檔案** | 支援 TXT、CSV、JSON、XML、RTF |
| 🔍 **表格檢測** | 自動檢測並格式化表格 |
| 🌏 **多語言** | 支援 100+ 種語言的 OCR |
| 🛠️ **CLI + API** | 可作為命令列工具或 Python 函式庫使用 |

---

## 🚀 快速開始

### 安裝

```bash
# 安裝全部功能
pip install docconvert-pro[all]

# 或依需求安裝特定功能
pip install docconvert-pro[pdf]        # PDF 支援
pip install docconvert-pro[docx]       # Word 支援
pip install docconvert-pro[excel]      # Excel 支援
pip install docconvert-pro[pptx]       # PowerPoint 支援
pip install docconvert-pro[html]       # HTML 支援
pip install docconvert-pro[ocr]        # OCR 支援
```

### 命令列使用

```bash
# 轉換單個檔案
docconvert document.pdf -o output.md

# 使用 OCR 轉換
docconvert scanned.pdf --ocr -o output.md

# 批次轉換檔案
docconvert *.pdf -o ./markdown/

# 遞迴轉換目錄
docconvert ./documents/ -r -o ./output/

# 列出支援的格式
docconvert --list-formats
```

### Python API 使用

```python
from docconvert_pro import DocumentConverter

# 建立轉換器
converter = DocumentConverter()

# 轉換檔案
result = converter.convert("document.pdf")
print(result.markdown)

# 使用選項轉換
from docconvert_pro.core import ConversionOptions

options = ConversionOptions(
    enable_ocr=True,
    ocr_language="chi_tra",  # 繁體中文
    detect_tables=True
)
result = converter.convert("document.pdf", options)

# 批次轉換
results = converter.convert_batch(["file1.pdf", "file2.docx"])

# 目錄轉換
results = converter.convert_directory("./docs/", recursive=True)
```

---

## 📖 詳細使用指南

### 支援的格式

| 格式 | 副檔名 | 特性 |
|------|--------|------|
| PDF | `.pdf` | 文字、表格、元資料、OCR |
| Word | `.docx` | 文字、表格、標題、格式 |
| Excel | `.xlsx`, `.xls` | 所有工作表、表格 |
| PowerPoint | `.pptx` | 幻燈片、文字、表格 |
| HTML | `.html`, `.htm` | 乾淨轉換、連結保留 |
| 文字 | `.txt` | 完全支援 |
| CSV | `.csv` | 表格轉換 |
| JSON | `.json` | 格式化程式碼區塊 |
| XML | `.xml` | 結構化轉換 |
| RTF | `.rtf` | 文字提取 |
| 圖片 | `.png`, `.jpg` 等 | OCR 文字提取 |

### 進階選項

```python
from docconvert_pro.core import ConversionOptions

options = ConversionOptions(
    # OCR 設定
    enable_ocr=True,
    ocr_language="chi_tra+eng",  # 繁體中文 + 英文
    
    # 表格設定
    detect_tables=True,
    pdf_extract_tables=True,
    
    # 圖片設定
    preserve_images=True,
    image_output_dir="./images",
    
    # 處理設定
    preserve_line_breaks=True,
    extract_metadata=True,
    
    # HTML 設定
    html_remove_scripts=True,
    html_remove_styles=True,
)
```

---

## 💡 設計理念

### 我們為什麼開發這個工具

現有的文件轉換工具通常：
- 需要複雜的依賴或外部服務
- 支援的格式有限
- 轉換過程中遺失格式
- 難以整合到工作流程中

**DocConvert-Pro** 透過以下方式解決這些問題：
- **零外部依賴**（純 Python 函式庫）
- **全面的格式支援**（15+ 種格式）
- **格式保留**（表格、標題、連結）
- **易於整合**（CLI + Python API）

---

## 📦 開發與部署

### 設定開發環境

```bash
# 克隆倉庫
git clone https://github.com/gitstq/DocConvert-Pro-v2.git
cd DocConvert-Pro-v2

# 建立虛擬環境
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 安裝依賴
pip install -r requirements.txt
pip install -e ".[all]"

# 執行測試
pytest tests/ -v
```

### 從原始碼建置

```bash
# 建置套件
python -m build

# 本地安裝
pip install dist/docconvert_pro-1.0.0-py3-none-any.whl
```

---

## 🤝 貢獻指南

我們歡迎貢獻！請遵循以下準則：

1. **Fork** 倉庫
2. **建立** 功能分支 (`git checkout -b feature/amazing-feature`)
3. **提交** 更改 (`git commit -m 'feat: 新增 amazing 功能'`)
4. **推送** 到分支 (`git push origin feature/amazing-feature`)
5. **開啟** Pull Request

### 提交訊息規範

- `feat:` 新功能
- `fix:` Bug 修復
- `docs:` 文件更改
- `refactor:` 程式碼重構
- `test:` 測試更改
- `chore:` 建置/工具更改

---

## 📄 開源授權

本專案採用 MIT 授權條款 - 詳見 [LICENSE](LICENSE) 檔案。

---

<div align="center">

**Made with ❤️ by the DocConvert Team**

⭐ Star us on GitHub — it motivates us to keep improving!

</div>
