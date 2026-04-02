#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
stock-investment-kb: 知识库更新脚本
用途：扫描PDF并提取核心内容，自动更新 SKILL.md 和 HTML 学习中心
"""

import os
import sys
import json
import datetime

SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL_MD = os.path.join(SKILL_DIR, "SKILL.md")
HTML_PATH = r"C:\Users\11\WorkBuddy\20260313114928\stock_learning_hub.html"
MEMORY_DIR = r"C:\Users\11\WorkBuddy\20260313114928\.workbuddy\memory"


def scan_books(book_dir: str) -> list:
    """扫描目录下的所有PDF文件"""
    try:
        pdfs = [f for f in os.listdir(book_dir) if f.lower().endswith('.pdf')]
        print(f"发现 {len(pdfs)} 本PDF书籍:")
        for i, f in enumerate(pdfs, 1):
            size = os.path.getsize(os.path.join(book_dir, f)) / 1024 / 1024
            print(f"  {i:2}. {f[:50]:<50} {size:.1f} MB")
        return pdfs
    except Exception as e:
        print(f"扫描失败: {e}")
        return []


def extract_text_fast(pdf_path: str, max_pages: int = 5) -> str:
    """快速提取PDF前几页文字"""
    try:
        import pdfplumber
        text = ""
        with pdfplumber.open(pdf_path) as pdf:
            total = len(pdf.pages)
            for i in range(min(max_pages, total)):
                t = pdf.pages[i].extract_text()
                if t:
                    text += t + "\n"
        return text[:2000]
    except ImportError:
        return "[需要安装pdfplumber: pip install pdfplumber]"
    except Exception as e:
        return f"[读取失败: {e}]"


def add_book_to_skill(book_name: str, author: str, category: str, core_contribution: str):
    """向SKILL.md添加新书条目"""
    with open(SKILL_MD, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 找到对应分类表格的末尾，添加新行
    cat_map = {
        "theory": "### 📐 经典理论体系",
        "mindset": "### 🧠 交易心法",
        "quant": "### 💻 量化编程",
        "technical": "### 📊 技术分析",
        "strategy": "### 🎯 实战策略",
        "basic": "### 📗 入门基础",
    }
    
    section = cat_map.get(category, "### 📊 技术分析")
    # 在章节表格末尾（下一个###之前）添加
    new_row = f"| N | {book_name} | {author} | {core_contribution} |"
    print(f"待添加: {new_row}")
    print("请手动更新 SKILL.md 或通过 AI 自动完成")
    return new_row


def log_study_note(note: str):
    """记录学习笔记到工作记忆"""
    today = datetime.date.today().strftime("%Y-%m-%d")
    log_file = os.path.join(MEMORY_DIR, f"{today}.md")
    
    os.makedirs(MEMORY_DIR, exist_ok=True)
    
    timestamp = datetime.datetime.now().strftime("%H:%M")
    entry = f"\n## {timestamp} 股票投资学习笔记\n{note}\n"
    
    with open(log_file, 'a', encoding='utf-8') as f:
        f.write(entry)
    print(f"学习笔记已记录到: {log_file}")


def show_stats():
    """显示知识库统计信息"""
    with open(SKILL_MD, 'r', encoding='utf-8') as f:
        content = f.read()
    
    import re
    tables = re.findall(r'\| \d+ \|.*?\|.*?\|.*?\|', content)
    print(f"\n📚 知识库统计:")
    print(f"  收录书籍: {len(tables)} 本")
    print(f"  SKILL.md 大小: {len(content)} 字符")
    print(f"  HTML 路径: {HTML_PATH}")
    print(f"  HTML 存在: {os.path.exists(HTML_PATH)}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法:")
        print("  python update_kb.py scan <书籍目录>    # 扫描PDF")
        print("  python update_kb.py stats              # 查看统计")
        print("  python update_kb.py note '<笔记内容>'  # 记录学习笔记")
        sys.exit(0)
    
    cmd = sys.argv[1]
    if cmd == "scan" and len(sys.argv) > 2:
        scan_books(sys.argv[2])
    elif cmd == "stats":
        show_stats()
    elif cmd == "note" and len(sys.argv) > 2:
        log_study_note(sys.argv[2])
    else:
        print(f"未知命令: {cmd}")
