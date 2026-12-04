"""正则表达式实验 1：验证手机号、邮箱、身份证号的常见格式"""

import re

# 全部用 fullmatch 调用，等价于在两端加 ^...$
# re.ASCII 让 \d 只匹配半角 0-9，避免全角数字（如 ８）被误判为合格
PATTERNS = {
    '手机号': re.compile(r'1[3-9]\d{9}', re.ASCII),
    '邮箱': re.compile(
        r'[A-Za-z0-9](?:[A-Za-z0-9._%+-]*[A-Za-z0-9])?'          # 本地部分：首尾必须是字母数字
        r'@'
        r'(?:[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?\.)+'        # 域名：每段首尾字母数字，禁止连续点
        r'[A-Za-z]{2,}',                                           # 顶级域名至少 2 个字母
        re.ASCII
    ),
    '身份证号': re.compile(
        r'[1-9]\d{5}'                              # 6 位地址码，首位非 0
        r'(?:18|19|20)\d{2}'                        # 4 位出生年份
        r'(?:0[1-9]|1[0-2])'                        # 月份 01~12
        r'(?:0[1-9]|[12]\d|3[01])'                  # 日期 01~31
        r'\d{3}'                                    # 3 位顺序码
        r'[\dXx]',                                  # 校验位：数字或 X
        re.ASCII
    ),
}


def check(kind, value):
    """完整匹配才算合格，避免 '138123456789' 这类前缀命中。"""
    pattern = PATTERNS[kind]
    return pattern.fullmatch(value) is not None


def main():
    print('支持的校验类型：', '、'.join(PATTERNS))
    print('输入格式：类型 取值    例如：手机号 13812345678')
    print('直接回车退出\n')

    while True:
        line = input('> ').strip()
        if not line:
            break

        parts = line.split(maxsplit=1)
        if len(parts) != 2 or parts[0] not in PATTERNS:
            print('  用法：类型 取值，类型必须是', '、'.join(PATTERNS))
            continue

        kind, value = parts
        ok = check(kind, value)
        print(f'  {kind} {value!r} → ' + ('格式合格 ✔' if ok else '格式不合格 ✘'))


if __name__ == '__main__':
    main()
