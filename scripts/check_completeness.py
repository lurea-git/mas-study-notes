#!/usr/bin/env python3
"""逐句完整性校验：比对「修复后抽取的英文原文」与「页面 md 里实际出现的英文」。

对每节：把原文按句切分，凡是足够长(>=8 词)的英文句，检查其连续 5-gram 是否
出现在该页 md 文本中。未命中的句子被标记为「疑似漏失」——再由人工判断是真漏译，
还是图/表/INFO 框被译成中文导致英文不在页面（后者属正常）。

用法：python3 scripts/check_completeness.py
"""
import re
import sys
import fitz

PDF = "source/Designing-Multi-Agent-Systems.pdf"
BASE = "docs/part1/ch01-understanding"

# (抽取用的小节标题, 对应 md 文件名, 用于头部裁剪的本节标题; None=不裁剪)
SECTIONS = [
    ("Introduction", "01-introduction.md", None),
    ("A Primer on Generative AI", "02-primer-genai.md", "A Primer on Generative AI"),
    ("Why Multiple Agents", "03-why-multiple-agents.md", "Why Multiple Agents"),
    ("What is an Agent", "04-what-is-an-agent.md", "What is an Agent"),
    ("What is a Multi-Agent System", "05-what-is-mas.md", "What is a Multi-Agent System"),
    ("Why Now", "06-why-now.md", "Why Now"),
    ("Choosing the Right AI Agent Architecture", "07-choosing-architecture.md",
     "Choosing the Right AI Agent Architecture"),
    ("Building Your First Multi-Agent System", "08-first-mas.md",
     "Building Your First Multi-Agent System"),
    ("Summary", "09-summary.md", "Summary"),
]


def load_toc(doc):
    return [(l, t.strip(), p) for l, t, p in doc.get_toc() if p and p > 0]


def find_heading(text, title):
    if not title:
        return -1
    if title in text:
        return text.index(title)
    m = re.search(r"\s+".join(re.escape(w) for w in title.split()), text)
    return m.start() if m else -1


RUNNING_HEADERS = [
    "Understanding Multi-Agent Systems",
    "Chapter 1. Understanding Multi-Agent Systems",
    "Chapter 1",
]


def strip_noise(txt):
    """剥离页眉/页脚噪声：章节运行标题、页码行。"""
    for h in RUNNING_HEADERS:
        txt = txt.replace(h, " ")
    # 去掉形如 "Introduction | 3" / "4 | Chapter 1" 的页脚
    txt = re.sub(r"\b\d+\s*\|\s*", " ", txt)
    txt = re.sub(r"\|\s*\d+\b", " ", txt)
    return txt


def extract(doc, toc, name, own_title):
    nl = name.lower()
    for i, (lvl, title, pg) in enumerate(toc):
        if nl in title.lower():
            end, nt = None, None
            for lvl2, t2, pg2 in toc[i + 1:]:
                if lvl2 <= lvl and pg2 > pg:
                    end, nt = pg2, t2.strip()
                    break
            end = end or doc.page_count
            txt = "\n".join(doc[p].get_text() for p in range(pg - 1, end))
            # 尾部裁剪：下一节标题处截断
            cut = find_heading(txt, nt)
            if cut != -1:
                txt = txt[:cut]
            # 头部裁剪：本节自身标题之前的内容（属上一节结尾）丢弃；
            # 第一节(Introduction)保留章首"This chapter covers"，故不裁。
            if own_title:
                lead = find_heading(txt, own_title)
                if lead > 0:
                    txt = txt[lead:]
            return strip_noise(txt)
    return ""


def norm(s):
    """归一化：小写、仅留字母数字与空格、压缩空白。"""
    s = s.lower().replace("’", "'").replace("“", '"').replace("”", '"')
    s = re.sub(r"[^a-z0-9%.\s]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def words(s):
    return norm(s).replace("%", " ").replace(".", " ").split()


def sentences(text):
    # 先按换行合并，再按句末标点切句
    flat = re.sub(r"\s+", " ", text)
    return re.split(r"(?<=[.!?:])\s+", flat)


def main():
    doc = fitz.open(PDF)
    toc = load_toc(doc)
    total_flagged = 0
    for name, fn, own_title in SECTIONS:
        src = extract(doc, toc, name, own_title)
        try:
            md = open(f"{BASE}/{fn}", encoding="utf-8").read()
        except FileNotFoundError:
            print(f"[缺文件] {fn}")
            continue
        md_words = words(md)
        md_grams = set(
            " ".join(md_words[i:i + 5]) for i in range(len(md_words) - 4)
        )
        flagged = []
        for sent in sentences(src):
            w = words(sent)
            if len(w) < 8:
                continue
            # 跳过图/表/框/标记行：这些按设计只译中文、不保留英文，英文必然不命中
            if re.match(r"\s*(figure|table)\s*\d", sent.strip().lower()) or \
               re.search(r"\b(INFO|LIGHTBULB|TIP|WARNING|NOTE)\b", sent[:40]):
                continue
            grams = [" ".join(w[i:i + 5]) for i in range(len(w) - 4)]
            hit = sum(1 for g in grams if g in md_grams)
            # 命中率低于 30% 视为疑似漏失
            if grams and hit / len(grams) < 0.30:
                flagged.append((hit / len(grams), sent.strip()[:150]))
        print(f"\n===== {fn}  ({name}) =====")
        if not flagged:
            print("  ✅ 全部长句均有覆盖")
        else:
            total_flagged += len(flagged)
            print(f"  ⚠️ {len(flagged)} 句疑似未覆盖（需人工判断 真漏译 / 图表转中文）：")
            for ratio, s in flagged:
                print(f"    [{ratio:.0%}] {s}")
    print(f"\n========== 合计疑似未覆盖句: {total_flagged} ==========")


if __name__ == "__main__":
    main()
