# -*- coding: utf-8 -*-
"""Lint 扫描脚本：索引一致性 + 死链/孤儿页面 + 认知冲突"""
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

file_basenames = set(b for _, b in all_files)
file_count = len(all_files)

# 读取 index.md
index_path = os.path.join(WIKI, "index.md")
with open(index_path, "r", encoding="utf-8") as fh:
    index_content = fh.read()

# 提取 index.md 中的所有 [[links]]
index_links = re.findall(r'\[\[([^\]\|]+?)\]\]', index_content)
index_link_set = set(index_links)

# 读取每个文件，提取其中的 [[links]]
file_links = {}  # rel_path -> set of links
link_ref_count = defaultdict(int)  # link -> count of files referencing it
for rel, basename in all_files:
    fpath = os.path.join(WIKI, rel)
    with open(fpath, "r", encoding="utf-8") as fh:
        content = fh.read()
    links = set(re.findall(r'\[\[([^\]\|]+?)\]\]', content))
    file_links[rel] = links
    for l in links:
        link_ref_count[l] += 1

# === 第1步：索引一致性检查 ===
# 已注册但文件不存在
registered_but_missing = []
for link in sorted(index_link_set):
    if link not in file_basenames:
        registered_but_missing.append(link)

# 文件存在但未注册
unregistered_files = []
for rel, basename in all_files:
    if basename not in index_link_set:
        unregistered_files.append((rel, basename))

# === 第2步：双向链接健康检查 ===
# 死链：所有文件中的 [[links]] 指向不存在的页面
dead_links = []  # (source_file, target_link)
for rel, links in file_links.items():
    for link in sorted(links):
        if link not in file_basenames:
            dead_links.append((rel, link))

# 孤儿页面：从未被任何其他页面引用（排除 index.md 的引用，排除 self-reference）
orphan_pages = []
for rel, basename in all_files:
    # 计算被其他页面引用的次数
    total_refs = link_ref_count.get(basename, 0)
    # 减去 self-reference
    if basename in file_links[rel]:
        total_refs -= 1
    if total_refs == 0:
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
    "unregistered_files": unregistered_files,
    "dead_links": dead_links,
    "dead_link_count": len(dead_links),
    "orphan_pages": orphan_pages,
    "orphan_count": len(orphan_pages),
    "conflict_pages": conflict_pages,
    "conflict_count": len(conflict_pages),
}

print(json.dumps(report, ensure_ascii=False, indent=2))
