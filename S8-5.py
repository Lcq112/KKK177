"""正则表达式实验 5（综合）：统计文本中符合指定正则模式的字符串数量

数据来源：桌面 05_课程评论.txt
用法：
    python S8-5.py                                   # 统计内置的六类模式
    python S8-5.py "正则"                            # 额外统计自定义模式
    python S8-5.py "re\\.[a-z]+" D:\\path\\file.txt   # 自定义模式 + 指定文件
"""

import re
import sys
import unicodedata
from pathlib import Path

DEFAULT_TXT = Path.home() / 'Desktop' / '05_课程评论.txt'

# 待统计的模式：名称 → 正则
PATTERNS = {
    '话题标签': re.compile(r'#[^#\s]{1,20}#'),
    '邮箱': re.compile(r'[\w.+-]+@[\w-]+\.[\w.-]+', re.ASCII),
    '手机号': re.compile(r'(?<!\d)1[3-9]\d{9}(?!\d)', re.ASCII),
    '身份证号': re.compile(r'(?<!\d)[1-9]\d{5}(?:18|19|20)\d{2}(?:0[1-9]|1[0-2])'
                       r'(?:0[1-9]|[12]\d|3[01])\d{3}[\dXx](?!\d)', re.ASCII),
    'URL': re.compile(r'https?://[^\s#，。]+', re.ASCII),
    're 函数': re.compile(r'\bre\.[A-Za-z_]+', re.ASCII),
}


def width(text):
    return sum(2 if unicodedata.east_asian_width(ch) in ('W', 'F') else 1
               for ch in text)


def pad(text, w):
    return text + ' ' * max(0, w - width(text))


def count_pattern(pattern, text):
    """返回命中次数、去重后的取值、以及每行的命中分布。"""
    hits = [m.group() for m in pattern.finditer(text)]
    per_line = [len(pattern.findall(line)) for line in text.splitlines()]
    return hits, sorted(set(hits)), per_line


def main():
    args = [a for a in sys.argv[1:]]
    custom = None
    path = DEFAULT_TXT

    # 第一个参数若不像路径，就当作自定义模式
    if args:
        if Path(args[0]).exists() or args[0].lower().endswith('.txt'):
            path = Path(args[0])
            args = args[1:]
        if args:
            custom = args[0]
            path = Path(args[1]) if len(args) > 1 else path

    if not path.exists():
        print('找不到文件：', path)
        return 1

    text = path.read_text(encoding='utf-8')
    lines = text.splitlines()
    print(f'数据文件：{path}')
    print(f'行数：{len(lines)}，字符数：{len(text)}\n')

    print('=' * 58)
    print(pad('模式', 12) + pad('命中次数', 10) + pad('不同取值', 10) + '示例')
    print('-' * 58)
    summary = []
    for name, pattern in PATTERNS.items():
        hits, uniq, per_line = count_pattern(pattern, text)
        sample = uniq[0] if uniq else '—'
        print(pad(name, 12) + pad(str(len(hits)), 10) + pad(str(len(uniq)), 10) + sample)
        summary.append((name, len(hits), len(uniq), uniq, per_line))
    print('-' * 58)
    print(f'合计命中 {sum(s[1] for s in summary)} 处')

    # 每类的前三名
    for name, total, nuniq, uniq, per_line in summary:
        if not uniq:
            continue
        freq = {}
        for v in uniq:
            freq[v] = len(re.findall(re.escape(v), text))
        top = sorted(freq.items(), key=lambda kv: -kv[1])[:3]
        print(f'\n[{name}] 出现最多的前 3 个：')
        for value, n in top:
            print(f'    {pad(value, 28)}{n:>2} 次')

    # 命中行数统计（哪几行含话题标签）
    tags = PATTERNS['话题标签']
    tag_lines = [i for i, line in enumerate(lines, 1) if tags.search(line)]
    print(f'\n带话题标签的行：{len(tag_lines)} 行 → {tag_lines}')

    # 自定义模式
    if custom:
        try:
            pat = re.compile(custom, re.ASCII)
        except re.error as exc:
            print(f'\n自定义模式无效：{exc}')
            return 1
        hits = [m.group() for m in pat.finditer(text)]
        print(f'\n=== 自定义模式 {custom!r} ===')
        print(f'命中 {len(hits)} 处，不同取值 {len(set(hits))} 个')
        if hits:
            print('前 10 个：', hits[:10])

    return 0


if __name__ == '__main__':
    sys.exit(main())
