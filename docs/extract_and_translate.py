#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import pdfplumber
import re
import json
import sys

def extract_main_chapters(pdf_path):
    """提取主要章节（以数字开头的章节）"""
    chapters = []
    current_chapter = None
    current_content = []
    current_page_start = 0
    
    with pdfplumber.open(pdf_path) as pdf:
        print(f"总页数: {len(pdf.pages)}", file=sys.stderr)
        
        for page_num, page in enumerate(pdf.pages, 1):
            if page_num % 50 == 0:
                print(f"处理中: 第 {page_num} 页", file=sys.stderr)
            
            text = page.extract_text()
            if not text:
                continue
            
            lines = text.split('\n')
            
            for line in lines:
                line = line.strip()
                if not line:
                    continue
                
                # 识别主要章节标题（以数字开头，如 "1 Introduction", "2 LexicalElements"）
                # 匹配格式：数字 + 空格 + 大写字母开头的单词
                main_chapter_pattern = r'^(\d+)\s+([A-Z][a-zA-Z\s]+?)(?:\s+\d+)?$'
                match = re.match(main_chapter_pattern, line)
                
                if match:
                    chapter_num = match.group(1)
                    chapter_title = match.group(2).strip()
                    
                    # 保存之前的章节
                    if current_chapter:
                        chapters.append({
                            'number': current_chapter['number'],
                            'title': current_chapter['title'],
                            'content': '\n'.join(current_content),
                            'pages': (current_page_start, page_num - 1)
                        })
                    
                    # 开始新章节
                    current_chapter = {
                        'number': chapter_num,
                        'title': chapter_title
                    }
                    current_content = []
                    current_page_start = page_num
                else:
                    # 如果不是章节标题，添加到当前章节内容
                    if current_chapter:
                        current_content.append(line)
        
        # 保存最后一个章节
        if current_chapter:
            chapters.append({
                'number': current_chapter['number'],
                'title': current_chapter['title'],
                'content': '\n'.join(current_content),
                'pages': (current_page_start, len(pdf.pages))
            })
    
    return chapters

def translate_text(text):
    """简单的翻译函数 - 这里可以集成翻译API"""
    # 由于是技术文档，这里先返回原文
    # 实际使用时可以集成翻译服务
    return text

if __name__ == '__main__':
    pdf_path = 'arktsspecification.pdf'
    chapters = extract_main_chapters(pdf_path)
    
    print(f"找到 {len(chapters)} 个主要章节", file=sys.stderr)
    
    # 输出章节列表
    for chapter in chapters:
        print(f"章节 {chapter['number']}: {chapter['title']} (页 {chapter['pages'][0]}-{chapter['pages'][1]})", file=sys.stderr)
    
    # 保存为JSON
    with open('main_chapters.json', 'w', encoding='utf-8') as f:
        json.dump(chapters, f, ensure_ascii=False, indent=2)
    
    print("提取完成，结果已保存到 main_chapters.json", file=sys.stderr)

