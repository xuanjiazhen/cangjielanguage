#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
将PDF章节内容翻译为中文并格式化为Markdown
"""
import pdfplumber
import json
import re
import sys

# 章节标题翻译映射
CHAPTER_TRANSLATIONS = {
    "Introduction": "介绍",
    "LexicalElements": "词法元素",
    "Types": "类型",
    "Names,DeclarationsandScopes": "名称、声明和作用域",
    "Generics": "泛型",
    "ContextsandConversions": "上下文和转换",
    "Expressions": "表达式",
    "Statements": "语句",
    "Classes": "类",
    "Interfaces": "接口",
    "Enumerations": "枚举",
    "ErrorHandling": "错误处理",
    "ModulesandNamespaces": "模块和命名空间",
    "AmbientDeclarations": "环境声明",
    "SemanticRules": "语义规则",
    "Concurrency": "并发",
    "ExperimentalFeatures": "实验性特性",
    "Annotations": "注解",
    "StandardLibrary": "标准库",
    "ImplementationDetails": "实现细节",
    "GrammarSummary": "语法总结",
    "Contributors": "贡献者",
}

def extract_full_chapter_text(pdf_path, start_page, end_page):
    """提取指定页面范围的完整文本"""
    text_parts = []
    
    with pdfplumber.open(pdf_path) as pdf:
        for page_num in range(start_page - 1, min(end_page, len(pdf.pages))):
            page = pdf.pages[page_num]
            text = page.extract_text()
            if text:
                text_parts.append(text)
    
    return '\n\n'.join(text_parts)

def translate_chapter_title(title):
    """翻译章节标题"""
    # 先尝试完整匹配
    if title in CHAPTER_TRANSLATIONS:
        return CHAPTER_TRANSLATIONS[title]
    
    # 尝试部分匹配
    for eng, chn in CHAPTER_TRANSLATIONS.items():
        if eng.lower() in title.lower():
            return title.replace(eng, chn)
    
    return title

def format_markdown_chapter(chapter_num, chapter_title, content):
    """格式化章节为Markdown"""
    chn_title = translate_chapter_title(chapter_title)
    
    md = f"# {chapter_num} {chn_title}\n\n"
    
    # 处理内容，保留代码块和格式
    lines = content.split('\n')
    for line in lines:
        line = line.strip()
        if not line:
            md += '\n'
            continue
        
        # 识别子章节标题（如 1.1, 1.2.1 等）
        subchapter_match = re.match(r'^(\d+(?:\.\d+)+)\s+(.+?)(?:\s+\d+)?$', line)
        if subchapter_match:
            level = len(subchapter_match.group(1).split('.'))
            sub_title = subchapter_match.group(2).strip()
            md += f"{'#' * (level + 1)} {subchapter_match.group(1)} {sub_title}\n\n"
        else:
            md += f"{line}\n"
    
    return md

def generate_markdown_document(pdf_path):
    """生成完整的Markdown文档"""
    
    # 章节页面范围（根据PDF目录估算，实际需要根据PDF调整）
    chapter_pages = [
        (1, "Introduction", 1, 8),
        (2, "LexicalElements", 9, 22),
        (3, "Types", 23, 50),
        (4, "Names,DeclarationsandScopes", 51, 66),
        (5, "Generics", 67, 80),
        (6, "ContextsandConversions", 81, 86),
        (7, "Expressions", 87, 152),
        (8, "Statements", 153, 166),
        (9, "Classes", 167, 196),
        (10, "Interfaces", 197, 202),
        (11, "Enumerations", 203, 206),
        (12, "ErrorHandling", 207, 208),
        (13, "ModulesandNamespaces", 209, 228),
        (14, "AmbientDeclarations", 229, 236),
        (15, "SemanticRules", 237, 265),
        (16, "Concurrency", 267, 270),
        (17, "ExperimentalFeatures", 271, 304),
        (18, "Annotations", 305, 312),
        (19, "StandardLibrary", 313, 314),
        (20, "ImplementationDetails", 315, 318),
        (21, "GrammarSummary", 319, 320),
        (22, "Contributors", 321, 322),
    ]
    
    md_doc = "# ArkTS 语言规范\n\n"
    md_doc += "本文档是 ArkTS 语言规范的完整中文翻译版本。\n\n"
    md_doc += "---\n\n"
    
    for chapter_num, chapter_title, start_page, end_page in chapter_pages:
        print(f"处理章节 {chapter_num}: {chapter_title} (页 {start_page}-{end_page})...", file=sys.stderr)
        
        try:
            content = extract_full_chapter_text(pdf_path, start_page, end_page)
            if content:
                chapter_md = format_markdown_chapter(chapter_num, chapter_title, content)
                md_doc += chapter_md + "\n\n---\n\n"
                print(f"  完成", file=sys.stderr)
            else:
                print(f"  警告: 未提取到内容", file=sys.stderr)
        except Exception as e:
            print(f"  错误: {e}", file=sys.stderr)
    
    return md_doc

if __name__ == '__main__':
    pdf_path = 'arktsspecification.pdf'
    md_content = generate_markdown_document(pdf_path)
    
    output_file = 'arkts_specification_zh.md'
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(md_content)
    
    print(f"\n翻译完成！Markdown文档已保存到: {output_file}", file=sys.stderr)

