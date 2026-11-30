"""题目1：输入字符串，统计长度、字母数、数字数、空格数及其他字符数。"""


def main():
    s = input('请输入一个字符串: ')

    total = len(s)
    letters = sum(1 for ch in s if ch.isalpha())
    digits = sum(1 for ch in s if ch.isdigit())
    spaces = sum(1 for ch in s if ch == ' ')
    others = total - letters - digits - spaces

    print()
    print('-' * 26)
    print(f'{"总长度":<8}{total:>6}')
    print(f'{"字母个数":<8}{letters:>6}')
    print(f'{"数字个数":<8}{digits:>6}')
    print(f'{"空格个数":<8}{spaces:>6}')
    print(f'{"其他字符":<8}{others:>6}')
    print('-' * 26)


if __name__ == '__main__':
    main()
