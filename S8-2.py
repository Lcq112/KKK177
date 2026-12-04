"""正则表达式实验 2：从混合文本中提取数字、英文单词和日期

数据来源：桌面 02_混合文本.txt
用法：python S8-2.py [可选的 txt 路径]
"""

import re
import sys
from pathlib import Path

DEFAULT_TXT = Path.home() / 'Desktop' / '02_混合文本.txt'

# 各类模式，统一加 re.ASCII，避免全角数字混进来
RE_NUMBER = re.compile(r'(?<![\w.])[+-]?\d+(?:\.\d+)?', re.ASCII)
RE_INT = re.compile(r'(?<![\w.\d])\d+(?![\d.])', re.ASCII)
RE_WORD = re.compile(r'[A-Za-z]{2,}', re.ASCII)
RE_DATE = re.compile(
    r'(?P<year>\d{4})[-/年](?P<month>\d{1,2})[-/月](?P<day>\d{1,2})日?',
    re.ASCII,
)
RE_EMAIL = re.compile(r'[\w.+-]+@[\w-]+\.[\w.-]+', re.ASCII)
RE_PHONE = re.compile(r'(?<!\d)1[3-9]\d{9}(?!\d)', re.ASCII)


def normalize(match):
    """把 2024/4/8、2024年4月8日 统一成 2024-04-08。"""
    y, m, d = (int(match.group(k)) for k in ('year', 'month', 'day'))
    return f'{y:04d}-{m:02d}-{d:02d}'


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_TXT
    if not path.exists():
        print('找不到文件：', path)
        return 1

    text = path.read_text(encoding='utf-8')
    print(f'数据文件：{path}')
    print(f'字符数：{len(text)}，行数：{len(text.splitlines())}\n')

    print('=== 1. 提取数字 ===')
    numbers = RE_NUMBER.findall(text)
    print(f'共 {len(numbers)} 个：')
    print(' ', numbers)

    print('\n=== 2. 提取英文单词 ===')
    words = RE_WORD.findall(text)
    uniq = sorted({w.lower() for w in words})
    print(f'共 {len(words)} 个（去重后 {len(uniq)} 个）：')
    print(' ', uniq)

    print('\n=== 3. 提取日期并统一格式 ===')
    raw_dates = RE_DATE.findall(text)          # findall 有分组时返回元组
    matches = list(RE_DATE.finditer(text))
    print(f'共 {len(matches)} 个日期，原文与归一化结果：')
    for m in matches:
        print(f'  {m.group(0):<14} → {normalize(m)}')

    counts = {}
    for m in matches:
        key = normalize(m)
        counts[key] = counts.get(key, 0) + 1
    print('\n按日期统计：')
    for day in sorted(counts):
        print(f'  {day}  {counts[day]:>2} 次')

    print('\n=== 4. 顺带提取的联系方式 ===')
    print('邮箱 :', sorted(set(RE_EMAIL.findall(text))))
    print('手机 :', sorted(set(RE_PHONE.findall(text))))

    return 0


if __name__ == '__main__':
    sys.exit(main())
