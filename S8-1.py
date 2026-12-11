"""正则表达式实验 1：验证手机号、邮箱、身份证号等常见格式

数据来源：桌面 01_待验证清单.csv（序号, 类型, 取值）
用法：python S8-1.py [可选的 csv 路径]
"""

import csv
import re
import sys

import unicodedata
from pathlib import Path

DEFAULT_CSV = Path.home() / 'Desktop' / '01_待验证清单.csv'

# re.ASCII 让 \d 只匹配半角 0-9，避免全角８被当成数字
PATTERNS = {
    '手机号': re.compile(r'1[3-9]\d{9}', re.ASCII),
    '邮箱': re.compile(
        r'[A-Za-z0-9](?:[A-Za-z0-9._%+-]*[A-Za-z0-9])?'
        r'@'
        r'(?:[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?\.)+'
        r'[A-Za-z]{2,}',
        re.ASCII,
    ),
    '身份证号': re.compile(
        r'[1-9]\d{5}'
        r'(?:18|19|20)\d{2}'
        r'(?:0[1-9]|1[0-2])'
        r'(?:0[1-9]|[12]\d|3[01])'
        r'\d{3}'
        r'[\dXx]',
        re.ASCII,
    ),
}


def width(text):
    """中文按两列算，保证表格对齐。"""
    return sum(2 if unicodedata.east_asian_width(ch) in ('W', 'F') else 1
               for ch in text)


def pad(text, w):
    return text + ' ' * max(0, w - width(text))


def validate(kind, value):
    pattern = PATTERNS.get(kind)
    return None if pattern is None else pattern.fullmatch(value) is not None


def load(path):
    with open(path, encoding='utf-8-sig', newline='') as f:
        return [{k: (v or '').strip() for k, v in row.items()}
                for row in csv.DictReader(f)]


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_CSV
    if not path.exists():
        print('找不到文件：', path)
        return 1

    rows = load(path)
    print(f'数据文件：{path}')
    print(f'共 {len(rows)} 条记录\n')

    header = pad('序号', 6) + pad('类型', 10) + pad('取值', 32) + '结果'
    print(header)
    print('-' * width(header))

    stats, failed, unknown = {}, [], 0
    for row in rows:
        no, kind, value = row.get('序号', ''), row.get('类型', ''), row.get('取值', '')
        ok = validate(kind, value)

        if ok is None:
            mark, unknown = '未知类型', unknown + 1
        else:
            mark = '合格 ✔' if ok else '不合格 ✘'
            b = stats.setdefault(kind, {'total': 0, 'pass': 0})
            b['total'] += 1
            b['pass'] += ok
            if not ok:
                failed.append((no, kind, value))

        print(pad(no, 6) + pad(kind, 10) + pad(value, 32) + mark)

    print('-' * width(header))

    print('\n=== 分类统计 ===')
    total = passed = 0
    for kind, pattern in PATTERNS.items():
        b = stats.get(kind, {'total': 0, 'pass': 0})
        total += b['total']
        passed += b['pass']
        rate = b['pass'] / b['total'] * 100 if b['total'] else 0
        print(f'  {pad(kind, 10)}共 {b["total"]:>2} 条，合格 {b["pass"]:>2} 条，'
              f'不合格 {b["total"] - b["pass"]:>2} 条，合格率 {rate:5.1f}%')
    if total:
        print(f'  {pad("合计", 10)}共 {total} 条，合格 {passed} 条，'
              f'不合格 {total - passed} 条，合格率 {passed / total * 100:.1f}%')
    if unknown:
        print(f'  另有 {unknown} 条类型无法识别')

    if failed:
        print('\n=== 不合格明细 ===')
        for no, kind, value in failed:
            print(f'  序号{no:>3}  {pad(kind, 9)}{value}')

    return 0


if __name__ == '__main__':
    sys.exit(main())
