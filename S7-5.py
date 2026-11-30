"""综合题：字符串加密/解密 + 单词统计小程序

1) 凯撒密码加密 / 解密（保留大小写、数字和符号不动）
2) 单词统计（统计出现次数最多的几个单词）
"""

import re
from collections import Counter


def caesar(text, shift):
    """凯撒密码：每个字母在字母表上移动 shift 位，其他字符原样保留。"""
    out = []
    for ch in text:
        if 'a' <= ch <= 'z':
            out.append(chr((ord(ch) - ord('a') + shift) % 26 + ord('a')))
        elif 'A' <= ch <= 'Z':
            out.append(chr((ord(ch) - ord('A') + shift) % 26 + ord('A')))
        else:
            out.append(ch)
    return ''.join(out)


def encrypt(text, key):
    return caesar(text, key)


def decrypt(text, key):
    return caesar(text, -key)


def word_count(text, top=5):
    """按单词统计频率，返回前 top 个。"""
    words = re.findall(r"[A-Za-z']+", text.lower())
    return Counter(words), len(words)


def show_menu():
    print()
    print('=' * 34)
    print('  1. 加密')
    print('  2. 解密')
    print('  3. 单词统计')
    print('  0. 退出')
    print('=' * 34)


def main():
    while True:
        show_menu()
        choice = input('请选择: ').strip()

        if choice == '0':
            print('再见')
            break

        if choice in ('1', '2'):
            text = input('输入文本: ')
            try:
                key = int(input('输入密钥（1~25 的整数）: '))
            except ValueError:
                print('密钥必须是整数')
                continue
            key %= 26
            if choice == '1':
                print('加密结果:', encrypt(text, key))
            else:
                print('解密结果:', decrypt(text, key))

        elif choice == '3':
            text = input('输入一段英文: ')
            counter, total = word_count(text)
            print(f'共 {total} 个单词，不同词形 {len(counter)} 个')
            print('出现最多的前 5 个：')
            for word, n in counter.most_common(5):
                print(f'  {word:<12}{n:>4} 次')

        else:
            print('无效选项')


if __name__ == '__main__':
    main()
