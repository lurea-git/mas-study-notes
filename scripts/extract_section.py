#!/usr/bin/env python3
"""按 PDF 内嵌目录(TOC)抽取某一小节的英文原文，供逐节翻译取材。

用法：
  # 列出全书 TOC（含每条的层级、标题、起始页）
  python3 scripts/extract_section.py --toc

  # 按标题抽取某小节（匹配 TOC 标题，区分到该节下一个同级/更高级条目为止）
  python3 scripts/extract_section.py --section "A Primer on Generative AI"

  # 直接按物理页码范围抽取（1-based，含起止）
  python3 scripts/extract_section.py --pages 30 32

说明：本脚本只读 PDF，不做机器翻译；翻译与讲解由人工/Claude 逐段产出。
"""
import argparse
import sys
import fitz  # PyMuPDF

PDF = "source/Designing-Multi-Agent-Systems.pdf"


def load_toc(doc):
    """返回 [(level, title, start_page_1based), ...]，过滤无效页。"""
    return [(lvl, title.strip(), pg) for lvl, title, pg in doc.get_toc() if pg and pg > 0]


def print_toc(doc):
    for lvl, title, pg in load_toc(doc):
        print(f"{pg:>4}  L{lvl}  {'  ' * (lvl - 1)}{title}")


def find_section_range(toc, name):
    """返回匹配小节的 (title, start_1based, end_1based_inclusive, level, next_title)。

    关键修正：正文常延续到「下一节起始页」的顶部（在下一节标题之前），
    若用 end = 下一节起始页 - 1 会丢掉这部分。故 end 取「下一节起始页」(含)，
    再由 extract_pages 在下一节标题处截断，既不丢内容也不混入下一节。"""
    name_l = name.lower()
    for i, (lvl, title, pg) in enumerate(toc):
        if name_l in title.lower():
            end, next_title = None, None
            for lvl2, t2, pg2 in toc[i + 1:]:
                if lvl2 <= lvl and pg2 > pg:
                    end = pg2          # 含边界页（之前是 pg2 - 1）
                    next_title = t2.strip()
                    break
            return title, pg, end, lvl, next_title
    return None, None, None, None, None


def extract_pages(doc, start_1, end_1, next_title=None):
    end_1 = end_1 or doc.page_count
    chunks = []
    for p in range(start_1 - 1, end_1):  # 转 0-based
        if 0 <= p < doc.page_count:
            chunks.append(doc[p].get_text())
    text = "\n".join(chunks)
    # 在下一节标题处截断，去掉混入的下一节开头（标题可能跨行，做宽松匹配）
    if next_title:
        cut = _find_heading(text, next_title)
        if cut != -1:
            text = text[:cut].rstrip()
    return text


def _find_heading(text, title):
    """在 text 中定位下一节标题出现位置（容忍 PDF 把标题按空格/换行拆开）。"""
    if title in text:
        return text.index(title)
    # 宽松匹配：把标题按空白拆词，允许词间出现任意空白/换行
    import re
    pattern = r"\s+".join(re.escape(w) for w in title.split())
    m = re.search(pattern, text)
    return m.start() if m else -1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--toc", action="store_true", help="打印全书目录")
    ap.add_argument("--section", help="按小节标题抽取英文原文")
    ap.add_argument("--pages", nargs=2, type=int, metavar=("START", "END"),
                    help="按物理页码范围抽取(1-based,含起止)")
    args = ap.parse_args()

    doc = fitz.open(PDF)
    if args.toc:
        print_toc(doc)
    elif args.section:
        toc = load_toc(doc)
        title, s, e, lvl, next_title = find_section_range(toc, args.section)
        if not title:
            print(f"未找到匹配小节：{args.section}", file=sys.stderr)
            sys.exit(1)
        print(f"# {title}  (pp.{s}-{e or doc.page_count}, L{lvl}, 截止于: {next_title})\n",
              file=sys.stderr)
        print(extract_pages(doc, s, e, next_title))
    elif args.pages:
        print(extract_pages(doc, args.pages[0], args.pages[1]))
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
