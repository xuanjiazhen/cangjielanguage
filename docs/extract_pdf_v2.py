#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import pdfplumber
import re
import sys

def extract_pdf_content(pdf_path, max_pages=50):
    """提取PDF前几页内容，用于分析结构"""
    with pdfplumber.open(pdf_path) as pdf:
        print(f"PDF总页数: {len(pdf.pages)}\n", file=sys.stderr)
        
        # 提取前50页看看结构
        for page_num in range(min(max_pages, len(pdf.pages))):
            page = pdf.pages[page_num]
            text = page.extract_text()
            if text:
                print(f"=== 第 {page_num + 1} 页 ===", file=sys.stderr)
                # 只显示前20行
                lines = text.split('\n')[:20]
                for line in lines:
                    if line.strip():
                        print(line[:100], file=sys.stderr)
                print("\n", file=sys.stderr)

if __name__ == '__main__':
    pdf_path = '/root/code/cangjie_docs/arktsspecification.pdf'
    extract_pdf_content(pdf_path, max_pages=30)

