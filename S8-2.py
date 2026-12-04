"""正则表达式实验 2：从混合文本中提取数字、英文单词和日期"""

import re

TEXT = """
订单 A2024-0311 于 2024-03-11 提交，金额 1299.50 元，数量 3 件；
客户编号 10086，联系电话 13812345678。
备注：urgent delivery, please call before 2024-03-12 18:30。
另一个日期写成 2024/3/5，还有 2024年3月11日 这种中文写法。
"""


def main():
    print('原文：')
    print(TEXT.strip())
    print()

    # 整数和小数；允许负号，但不让 “A2024-0311” 里的横杠被当成负号
    numbers = re.findall(r'(?<![\w.])-?\d+(?:\.\d+)?', TEXT, re.ASCII)
    print('全部数字 :', numbers)

    # 只取纯整数
    ints = re.findall(r'(?<![\d.])\d+(?![\d.])', TEXT, re.ASCII)
    print('纯整数   :', ints)

    # 英文单词，按词边界切
    words = re.findall(r'[A-Za-z]+', TEXT)
    print('英文单词 :', words)
    print('去重小写 :', sorted({w.lower() for w in words}))

    # 日期：分别匹配 YYYY-MM-DD、YYYY/M/D、YYYY年M月D日
    dates = re.findall(r'\d{4}[-/年]\d{1,2}[-/月]\d{1,2}日?', TEXT, re.ASCII)
    print('日期     :', dates)

    # 用迭代器逐个取，便于同时拿到位置
    print('\n带位置的日期：')
    for m in re.finditer(r'\d{4}[-/年]\d{1,2}[-/月]\d{1,2}日?', TEXT, re.ASCII):
        print(f'  {m.group():<14} 起始下标 {m.start()}，结束下标 {m.end()}')


if __name__ == '__main__':
    main()
