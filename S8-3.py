"""正则表达式实验 3：用 re.sub() 做敏感词替换和空白压缩

数据来源：桌面 03_违规留言.txt
用法：python S8-3.py [可选的 txt 路径]
"""

import re
import sys
from pathlib import Path

DEFAULT_TXT = Path.home() / 'Desktop' / '03_违规留言.txt'

# 违规词表：既包括垃圾广告的招徕话术，也包括正文里的推广词
BAD_WORDS = [
    '广告', '加微信', '代考', '代写', '刷单', '兼职',
    '免费领取', '点击链接', '优惠券', '价格面议',
]

BAD_RE = re.compile('|'.join(map(re.escape, BAD_WORDS)))


def mask(match):
    """按原词长度生成等长星号，保持版面不变。"""
    return '*' * len(match.group())


def squeeze(text):
    """把行内连续空白（含制表符、全角空格）压成一个空格，并去掉空行。"""
    lines = []
    for line in text.splitlines():
        cleaned = re.sub(r'[ \t\u3000]+', ' ', line).strip()
        if cleaned:
            lines.append(cleaned)
    return '\n'.join(lines)


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_TXT
    if not path.exists():
        print('找不到文件：', path)
        return 1

    text = path.read_text(encoding='utf-8')
    lines = text.splitlines()
    print(f'数据文件：{path}')
    print(f'原始行数：{len(lines)}，原始字符数：{len(text)}\n')

    # ---------- 1. 敏感词替换 ----------
    hits = list(BAD_RE.finditer(text))
    print('=== 1. 敏感词识别 ===')
    print(f'共命中 {len(hits)} 处：', sorted({m.group() for m in hits}))
    masked = BAD_RE.sub(mask, text)

    # ---------- 2. 空白压缩 ----------
    squeezed = squeeze(text)
    print('\n=== 2. 空白压缩效果 ===')
    print(f'压缩后行数：{len(squeezed.splitlines())}，'
          f'字符数：{len(squeezed)}（原 {len(text)}）')

    # ---------- 3. 组合处理 ----------
    cleaned = squeeze(BAD_RE.sub(mask, text))
    print('\n=== 3. 清洗后的文本（前 8 行）===')
    for line in cleaned.splitlines()[:8]:
        print('  ' + line)

    # ---------- 4. 定位违规行 ----------
    print('\n=== 4. 违规行定位（保留行号，便于人工复核）===')
    flagged = 0
    for no, line in enumerate(lines, 1):
        found = BAD_RE.findall(line)
        if found:
            flagged += 1
            shown = re.sub(r'[ \t\u3000]+', ' ', line).strip()[:60]
            print(f'  第 {no:>2} 行  命中 {len(found)} 处 {found}')
            print('         ' + shown)
    print(f'\n  共 {flagged} 行违规，占 {flagged / len(lines) * 100:.1f}%')

    return 0


if __name__ == '__main__':
    sys.exit(main())
