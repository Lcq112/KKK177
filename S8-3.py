"""正则表达式实验 3：用 re.sub() 做敏感词替换和空白压缩"""

import re

BAD_WORDS = ['垃圾', '广告', '内幕', '暴力']

TEXT = """
这  是   一条    被  插入 大量   空格 的   文本 。
里面出现了垃圾内容，还有广告链接，以及一些内幕消息。
请把   它们   都  处理掉， 顺便 压缩 空白。
"""


def mask(match):
    """按词长决定星号个数，保留可读性。"""
    return '*' * len(match.group())


def main():
    print('原文：')
    print(TEXT)
    print('-' * 50)

    # 1. 敏感词替换成等长星号
    pattern = '|'.join(map(re.escape, BAD_WORDS))
    masked = re.sub(pattern, mask, TEXT)
    print('敏感词脱敏后：')
    print(masked)
    print('-' * 50)

    # 2. 空白压缩：连续空白 → 单个空格
    squeezed = re.sub(r'\s+', ' ', TEXT).strip()
    print('空白压缩后：')
    print(squeezed)
    print('-' * 50)

    # 3. 两者一起做，还可以限制替换次数
    limit = 2
    print(f'只替换前 {limit} 处敏感词：')
    print(re.sub(pattern, mask, TEXT, count=limit))
    print('-' * 50)

    # 4. 用命名分组做“保留原文并标注”的替换
    tagged = re.sub(pattern, r'【\g<0>已屏蔽】', TEXT)
    print('带标注的替换：')
    print(re.sub(r'\s+', ' ', tagged).strip())


if __name__ == '__main__':
    main()
