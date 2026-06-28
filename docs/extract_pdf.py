#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import pdfplumber
import re
import sys

def extract_pdf_content(pdf_path):
    """提取 PDF 内容并识别章节"""
    chapters = []
    current_chapter = None
    current_content = []
    
    with pdfplumber.open(pdf_path) as pdf:
        print(f"总页数: {len(pdf.pages)}", file=sys.stderr)
        
        for page_num, page in enumerate(pdf.pages, 1):
            if page_num % 100 == 0:
                print(f"处理中: 第 {page_num} 页", file=sys.stderr)
            
            text = page.extract_text()
            if not text:
                continue
            
            lines = text.split('\n')
            
            for line in lines:
                line = line.strip()
                if not line:
                    continue
                
                # 识别章节标题（通常是大写、数字开头、或特定格式）
                # 匹配类似 "1. Introduction" 或 "Chapter 1" 或 "1 INTRODUCTION" 等格式
                chapter_pattern = r'^(?:(?:第[一二三四五六七八九十\d]+[章节]|Chapter\s*\d+|CHAPTER\s*\d+|\d+\.?\s*[A-Z][A-Z\s]+)|(?:\d+\.\s*[A-Z][a-zA-Z\s]+))'
                
                if re.match(chapter_pattern, line, re.IGNORECASE):
                    # 保存之前的章节
                    if current_chapter:
                        chapters.append({
                            'title': current_chapter,
                            'content': '\n'.join(current_content)
                        })
                    
                    # 开始新章节
                    current_chapter = line
                    current_content = []
                else:
                    if current_chapter:
                        current_content.append(line)
                    else:
                        # 在找到第一个章节之前的内容
                        if not current_content:
                            current_content = [line]
                        else:
                            current_content.append(line)
        
        # 保存最后一个章节
        if current_chapter:
            chapters.append({
                'title': current_chapter,
                'content': '\n'.join(current_content)
            })
        elif current_content:
            # 如果没有找到章节标题，将整个内容作为一个章节
            chapters.append({
                'title': 'Introduction',
                'content': '\n'.join(current_content)
            })
    
    return chapters

if __name__ == '__main__':
    pdf_path = 'arktsspecification.pdf'
    chapters = extract_pdf_content(pdf_path)
    
    print(f"找到 {len(chapters)} 个章节", file=sys.stderr)
    
    # 输出前几个章节的标题以便检查
    for i, chapter in enumerate(chapters[:5]):
        print(f"\n章节 {i+1}: {chapter['title'][:100]}", file=sys.stderr)
    
    # 将结果保存到文件
    with open('pdf_chapters.json', 'w', encoding='utf-8') as f:
        import json
        json.dump(chapters, f, ensure_ascii=False, indent=2)
    
    print("提取完成，结果已保存到 pdf_chapters.json", file=sys.stderr)
