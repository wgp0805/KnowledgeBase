# -*- coding: utf-8 -*-
"""Lint 扫描脚本 v2：更精确的索引一致性 + 死链/孤儿页面 + 认知冲突"""
import os, re, json
from collections import defaultdict

WIKI = r"D:\java\KnowledgeBase\wiki"

# 收集所有 .md 文件（排除 index.md 和 log.md）
all_files = []
for root, dirs, files in os.walk(WIKI):
    for f in files:
        if f.endswith(".md") and f not in ("index.md", "log.md"):
            rel = os.path.relpath(os.path.join(root, f), WIKI)
            basename = f[:-3]  # 去掉 .md
            all_files.append((rel, basename))

# 构建 basename 查找表（大小写不敏感，模拟 Obsidian 行为）
basename_lower = {}
for rel, basename in all_files:
    basename_lower.setdefault(basename.lower(), []).append((rel, basename))

file_count = len(all_files)

# 读取 index.md
index_path = os.path.join(WIKI, "index.md")
with open(index_path, "r", encoding="utf-8") as fh:
    index_content = fh.read()

# 提取 index.md 中的 [[links]]（排除换行，避免跨行匹配）
index_links = re.findall(r'\[\[([^\]\|\n]+?)\]\]', index_content)
index_link_set = set(index_links)

# 读取每个文件，提取其中的 [[links]]
file_links = {}  # rel_path -> set of links
link_ref_count = defaultdict(int)  # link -> count of files referencing it
all_link_targets = set()  # 所有被引用的 link target

for rel, basename in all_files:
    fpath = os.path.join(WIKI, rel)
    with open(fpath, "r", encoding="utf-8") as fh:
        content = fh.read()
    links = set(re.findall(r'\[\[([^\]\|\n]+?)\]\]', content))
    file_links[rel] = links
    for l in links:
        link_ref_count[l] += 1
        all_link_targets.add(l)

def resolve_link(link):
    """尝试解析链接到实际文件，返回 (matched_basename, is_exact_match)"""
    # 精确匹配
    if link in basename_lower:
        matches = basename_lower[link]
        return matches[0][1], True
    # 大小写不敏感匹配
    if link.lower() in basename_lower:
        matches = basename_lower[link.lower()]
        return matches[0][1], False
    return None, False

# === 第1步：索引一致性检查 ===
# 已注册但文件不存在（精确 + 大小写不敏感都不匹配）
registered_but_missing = []
for link in sorted(index_link_set):
    matched, _ = resolve_link(link)
    if matched is None:
        registered_but_missing.append(link)

# 文件存在但未注册（basename 在 index.md 的 link 中找不到，大小写不敏感）
index_link_lower = set(l.lower() for l in index_link_set)
unregistered_files = []
for rel, basename in all_files:
    if basename.lower() not in index_link_lower:
        unregistered_files.append((rel, basename))

# === 第2步：双向链接健康检查 ===
# 死链：所有文件中的 [[links]] 指向不存在的页面
# 过滤掉明显的代码/bash 模式误报（包含特殊字符如 $, :, ", = 等的非典型链接名）
dead_links = []
for rel, links in file_links.items():
    for link in sorted(links):
        matched, exact = resolve_link(link)
        if matched is None:
            # 过滤代码模式误报：如果链接包含代码特征字符，标记为疑似误报
            is_code_pattern = bool(re.search(r'[\$\:\\"=\[\]space]', link)) and not link.strip().isalnum() and ' ' not in link
            dead_links.append((rel, link, is_code_pattern))

# 真实死链（排除代码模式误报）
real_dead_links = [(r, l) for r, l, cp in dead_links if not cp]
false_positive_links = [(r, l) for r, l, cp in dead_links if cp]

# 孤儿页面：从未被任何其他页面引用（排除 index.md 引用，排除 self-reference）
orphan_pages = []
for rel, basename in all_files:
    total_refs = link_ref_count.get(basename, 0)
    if basename in file_links[rel]:
        total_refs -= 1
    # 也考虑大小写不敏感的引用
    if total_refs == 0:
        # 检查是否有其他页面用不同大小写引用了它
        orphan_candidate = False
        for other_rel, other_links in file_links.items():
            if other_rel == rel:
                continue
            for ol in other_links:
                if ol.lower() == basename.lower():
                    orphan_candidate = True
                    break
            if orphan_candidate:
                break
        if not orphan_candidate:
            orphan_pages.append((rel, basename))

# === 第3步：认知冲突审查 ===
conflict_pages = []
for rel, basename in all_files:
    fpath = os.path.join(WIKI, rel)
    with open(fpath, "r", encoding="utf-8") as fh:
        content = fh.read()
    if "## 知识冲突" in content:
        conflict_pages.append((rel, basename))

# === 输出报告数据 ===
report = {
    "file_count": file_count,
    "index_link_count": len(index_link_set),
    "registered_but_missing": registered_but_missing,
    "registered_missing_count": len(registered_but_missing),
    "unregistered_files": unregistered_files,
    "unregistered_count": len(unregistered_files),
    "real_dead_links": real_dead_links,
    "real_dead_link_count": len(real_dead_links),
    "false_positive_links": false_positive_links,
    "false_positive_count": len(false_positive_links),
    "orphan_pages": orphan_pages,
    "orphan_count": len(orphan_pages),
    "conflict_pages": conflict_pages,
    "conflict_count": len(conflict_pages),
}

print(json.dumps(report, ensure_ascii=False, indent=2))
