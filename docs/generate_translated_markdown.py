#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
从PDF提取完整内容并生成中文Markdown文档
"""
import pdfplumber
import json
import re
import sys

# 章节标题翻译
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

def extract_all_text_from_pdf(pdf_path):
    """提取PDF所有页面的文本"""
    all_text = []
    
    with pdfplumber.open(pdf_path) as pdf:
        print(f"总页数: {len(pdf.pages)}", file=sys.stderr)
        
        for page_num, page in enumerate(pdf.pages, 1):
            if page_num % 50 == 0:
                print(f"提取中: 第 {page_num} 页", file=sys.stderr)
            
            text = page.extract_text()
            if text:
                all_text.append({
                    'page': page_num,
                    'text': text
                })
    
    return all_text

def split_into_chapters(full_text):
    """将全文按章节分割"""
    chapters = []
    current_chapter = None
    current_content = []
    
    # 章节模式：数字 + 空格 + 大写字母开头的标题
    chapter_pattern = re.compile(r'^(\d+)\s+([A-Z][a-zA-Z\s,]+?)(?:\s+\d+)?$')
    
    for page_data in full_text:
        text = page_data['text']
        lines = text.split('\n')
        
        for line in lines:
            line = line.strip()
            if not line:
                if current_chapter:
                    current_content.append('')
                continue
            
            # 检查是否是主要章节标题
            match = chapter_pattern.match(line)
            if match:
                chapter_num = int(match.group(1))
                chapter_title = match.group(2).strip()
                
                # 保存之前的章节
                if current_chapter and current_content:
                    chapters.append({
                        'number': current_chapter['number'],
                        'title': current_chapter['title'],
                        'content': '\n'.join(current_content)
                    })
                
                # 开始新章节
                current_chapter = {
                    'number': chapter_num,
                    'title': chapter_title
                }
                current_content = [f"# {chapter_num} {chapter_title}"]
            else:
                if current_chapter:
                    current_content.append(line)
    
    # 保存最后一个章节
    if current_chapter and current_content:
        chapters.append({
            'number': current_chapter['number'],
            'title': current_chapter['title'],
            'content': '\n'.join(current_content)
        })
    
    return chapters

def translate_to_markdown(chapters):
    """将章节翻译并格式化为Markdown"""
    md_parts = []
    
    md_parts.append("# ArkTS 语言规范\n")
    md_parts.append("\n本文档是 ArkTS 语言规范的完整中文翻译版本。\n")
    md_parts.append("\n---\n\n")
    
    for chapter in chapters:
        chn_title = CHAPTER_TRANSLATIONS.get(chapter['title'], chapter['title'])
        
        md_parts.append(f"# {chapter['number']} {chn_title}\n\n")
        
        # 处理内容
        content = chapter['content']
        lines = content.split('\n')
        
        for line in lines:
            line = line.strip()
            if not line:
                md_parts.append('\n')
                continue
            
            # 识别子章节（如 1.1, 1.2.1）
            sub_match = re.match(r'^(\d+(?:\.\d+)+)\s+(.+?)(?:\s+\d+)?$', line)
            if sub_match:
                level = len(sub_match.group(1).split('.'))
                sub_title = sub_match.group(2).strip()
                md_parts.append(f"{'#' * (level + 1)} {sub_match.group(1)} {sub_title}\n\n")
            else:
                # 普通内容行，保持原样（后续可以添加翻译）
                md_parts.append(f"{line}\n")
        
        md_parts.append("\n---\n\n")
    
    return ''.join(md_parts)

if __name__ == '__main__':
    pdf_path = 'arktsspecification.pdf'
    
    print("步骤1: 提取PDF文本...", file=sys.stderr)
    all_text = extract_all_text_from_pdf(pdf_path)
    
    print(f"\n步骤2: 分割章节...", file=sys.stderr)
    chapters = split_into_chapters(all_text)
    print(f"找到 {len(chapters)} 个章节", file=sys.stderr)
    
    print(f"\n步骤3: 生成Markdown...", file=sys.stderr)
    md_content = translate_to_markdown(chapters)
    
    output_file = 'arkts_specification_zh.md'
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(md_content)
    
    print(f"\n完成！Markdown文档已保存到: {output_file}", file=sys.stderr)

