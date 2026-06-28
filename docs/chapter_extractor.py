#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import pdfplumber
import re
import json
import sys

# 定义主要章节列表（根据目录）
MAIN_CHAPTERS = [
    (1, "Introduction"),
    (2, "LexicalElements"),
    (3, "Types"),
    (4, "Names,DeclarationsandScopes"),
    (5, "Generics"),
    (6, "ContextsandConversions"),
    (7, "Expressions"),
    (8, "Statements"),
    (9, "Classes"),
    (10, "Interfaces"),
    (11, "Enumerations"),
    (12, "ErrorHandling"),
    (13, "ModulesandNamespaces"),
    (14, "AmbientDeclarations"),
    (15, "SemanticRules"),
    (16, "Concurrency"),
    (17, "ExperimentalFeatures"),
    (18, "Annotations"),
    (19, "StandardLibrary"),
    (20, "ImplementationDetails"),
    (21, "GrammarSummary"),
    (22, "Contributors"),
]

def extract_chapter_content(pdf_path, chapter_num, chapter_title):
    """提取指定章节的内容"""
    content = []
    in_chapter = False
    next_chapter_found = False
    
    with pdfplumber.open(pdf_path) as pdf:
        for page_num, page in enumerate(pdf.pages, 1):
            text = page.extract_text()
            if not text:
                continue
            
            lines = text.split('\n')
            
            for line in lines:
                line = line.strip()
                if not line:
                    if in_chapter:
                        content.append('')
                    continue
                
                # 检查是否是当前章节的开始
                if not in_chapter:
                    pattern = rf'^{chapter_num}\s+{re.escape(chapter_title)}'
                    if re.match(pattern, line, re.IGNORECASE):
                        in_chapter = True
                        content.append(f"# {chapter_num} {chapter_title}")
                        content.append('')
                        continue
                
                # 检查是否是下一章节的开始
                if in_chapter and not next_chapter_found:
                    next_num = chapter_num + 1
                    if next_num <= 22:
                        next_pattern = rf'^{next_num}\s+'
                        if re.match(next_pattern, line):
                            next_chapter_found = True
                            break
                
                # 如果在章节内，添加内容
                if in_chapter:
                    content.append(line)
            
            if next_chapter_found:
                break
    
    return '\n'.join(content)

def extract_all_chapters(pdf_path):
    """提取所有章节"""
    chapters = []
    
    for chapter_num, chapter_title in MAIN_CHAPTERS:
        print(f"提取章节 {chapter_num}: {chapter_title}...", file=sys.stderr)
        content = extract_chapter_content(pdf_path, chapter_num, chapter_title)
        if content:
            chapters.append({
                'number': chapter_num,
                'title': chapter_title,
                'content': content
            })
            print(f"  完成，内容长度: {len(content)} 字符", file=sys.stderr)
        else:
            print(f"  警告: 未找到章节内容", file=sys.stderr)
    
    return chapters

if __name__ == '__main__':
    pdf_path = 'arktsspecification.pdf'
    chapters = extract_all_chapters(pdf_path)
    
    # 保存为JSON
    with open('chapters_content.json', 'w', encoding='utf-8') as f:
        json.dump(chapters, f, ensure_ascii=False, indent=2)
    
    print(f"\n提取完成，共 {len(chapters)} 个章节", file=sys.stderr)

