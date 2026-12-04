"""正则表达式实验 5（综合）：批量校验清单并统计合格数量

用法：
    python S8-5.py                     # 默认读取桌面上的待验证清单
    python S8-5.py D:\\path\\清单.csv    # 指定其他 CSV 文件

CSV 需要三列：序号, 类型, 取值
"""

import csv
import re
import sys
import unicodedata

DEFAULT_CSV = r'C:\Users\1\Desktop\01_待验证清单.csv'

# re.ASCII：让 \d 只吃半角数字，全角８这类字符不会被当成数字
PATTERNS = {
    '手机号': re.compile(r'1[3-9]\d{9}', re.ASCII),
    '邮箱': re.compile(
        r'[A-Za-z0-9](?:[A-Za-z0-9._%+-]*[A-Za-z0-9])?'
        r'@'
        r'(?:[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?\.)+'
        r'[A-Za-z]{2,}',
        re.ASCII
    ),
    '身份证号': re.compile(
        r'[1-9]\d{5}'
        r'(?:18|19|20)\d{2}'
        r'(?:0[1-9]|1[0-2])'
        r'(?:0[1-9]|[12]\d|3[01])'
        r'\d{3}'
        r'[\dXx]',
        re.ASCII
    ),
}

# 身份证校验位权重与映射，仅用于附加提示，不影响格式判定
WEIGHTS = [7, 9, 10, 5, 8, 4, 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2]
CHECK_CODES = '10X98765432'


def display_width(text):
    """中文按 2 列计算，保证表格对齐。"""
    return sum(2 if unicodedata.east_asian_width(ch) in ('W', 'F') else 1
               for ch in text)


def pad(text, width):
    return text + ' ' * max(0, width - display_width(text))


def is_valid(kind, value):
    pattern = PATTERNS.get(kind)
    if pattern is None:
        return None
    return pattern.fullmatch(value) is not None


def id_checksum_ok(value):
    """18 位身份证的校验位是否正确（可选提示）。"""
    if len(value) != 18:
        return False
    total = sum(int(c) * w for c, w in zip(value[:17], WEIGHTS))
    return value[17].upper() == CHECK_CODES[total % 11]


def load_rows(path):
    with open(path, encoding='utf-8-sig', newline='') as f:
        reader = csv.DictReader(f)
        rows = []
        for row in reader:
            rows.append({
                'no': (row.get('序号') or '').strip(),
                'kind': (row.get('类型') or '').strip(),
                'value': (row.get('取值') or '').strip(),
            })
        return rows


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_CSV
    try:
        rows = load_rows(path)
    except FileNotFoundError:
        print('找不到文件：', path)
        return 1

    print(f'数据文件：{path}')
    print(f'共 {len(rows)} 条待验证记录\n')

    col_no, col_kind, col_val, col_res = 6, 10, 30, 6
    header = (pad('序号', col_no) + pad('类型', col_kind)
              + pad('取值', col_val) + pad('结果', col_res))
    print(header)
    print('-' * display_width(header))

    stats = {}
    failed = []
    unknown = 0

    for row in rows:
        kind, value = row['kind'], row['value']
        ok = is_valid(kind, value)

        if ok is None:
            mark = '未知类型'
            unknown += 1
        else:
            mark = '合格' if ok else '不合格'
            bucket = stats.setdefault(kind, {'total': 0, 'pass': 0})
            bucket['total'] += 1
            if ok:
                bucket['pass'] += 1
            else:
                failed.append((row['no'], kind, value))

        line = (pad(row['no'], col_no) + pad(kind, col_kind)
                + pad(value, col_val) + mark)
        print(line)

    print('-' * display_width(header))

    print('\n=== 分类统计 ===')
    total_all = pass_all = 0
    for kind in PATTERNS:
        b = stats.get(kind, {'total': 0, 'pass': 0})
        total_all += b['total']
        pass_all += b['pass']
        rate = b['pass'] / b['total'] * 100 if b['total'] else 0
        print(f'  {pad(kind, 10)}共 {b["total"]:>2} 条，'
              f'合格 {b["pass"]:>2} 条，不合格 {b["total"] - b["pass"]:>2} 条，'
              f'合格率 {rate:5.1f}%')

    if total_all:
        print(f'  {pad("合计", 10)}共 {total_all} 条，合格 {pass_all} 条，'
              f'不合格 {total_all - pass_all} 条，'
              f'合格率 {pass_all / total_all * 100:.1f}%')
    if unknown:
        print(f'  另有 {unknown} 条类型无法识别')

    if failed:
        print('\n=== 不合格明细 ===')
        for no, kind, value in failed:
            print(f'  序号{no:>3}  {pad(kind, 8)}{value}')

    # 附加：对格式合格的身份证号额外检查校验位
    id_rows = [(r['no'], r['value']) for r in rows
               if r['kind'] == '身份证号' and is_valid(r['kind'], r['value'])]
    if id_rows:
        bad_sum = [(no, v) for no, v in id_rows if not id_checksum_ok(v)]
        print(f'\n=== 附加检查：{len(id_rows)} 个格式合格的身份证号中，'
              f'校验位错误的是 {len(bad_sum)} 个 ===')
        for no, v in bad_sum:
            print(f'  序号{no:>3}  {v}')

    return 0


if __name__ == '__main__':
    sys.exit(main())
