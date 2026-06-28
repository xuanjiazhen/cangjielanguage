#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import pdfplumber
import re
import json

def extract_full_text(pdf_path):
    """提取PDF完整文本"""
    full_text = []
    
    with pdfplumber.open(pdf_path) as pdf:
        print(f"总页数: {len(pdf.pages)}", file=sys.stderr)
        
        for page_num, page in enumerate(pdf.pages, 1):
            if page_num % 50 == 0:
                print(f"提取中: 第 {page_num} 页", file=sys.stderr)
            
            text = page.extract_text()
            if text:
                full_text.append({
                    'page': page_num,
                    'text': text
                })
    
    return full_text

if __name__ == '__main__':
    import sys
    pdf_path = 'arktsspecification.pdf'
    pages = extract_full_text(pdf_path)
    
    # 保存为JSON
    with open('full_text.json', 'w', encoding='utf-8') as f:
        json.dump(pages, f, ensure_ascii=False, indent=2)
    
    print(f"提取完成，共 {len(pages)} 页，结果已保存到 full_text.json", file=sys.stderr)

