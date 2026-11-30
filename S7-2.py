"""题目2：判断字符串是否为回文，并输出判断结果。"""


def is_palindrome(text):
    # 只保留字母和数字，统一转小写，忽略大小写和标点
    cleaned = ''.join(ch.lower() for ch in text if ch.isalnum())
    return cleaned == cleaned[::-1], cleaned


def main():
    s = input('请输入一个字符串: ')

    result, cleaned = is_palindrome(s)
    print()
    print('去符号并统一小写:', repr(cleaned))
    print('反转后          :', repr(cleaned[::-1]))

    if not cleaned:
        print('结果：没有可比较的字母或数字')
    elif result:
        print('结果：是回文 ✔')
    else:
        print('结果：不是回文 ✘')


if __name__ == '__main__':
    main()
