"""题目3：对字符串进行子串查找、替换、分割和连接。"""


def main():
    text = input('请输入主串  : ')
    sub = input('请输入子串  : ')

    # ---- 查找 ----
    pos = text.find(sub)
    print()
    print('=== 查找 ===')
    if pos == -1:
        print(f'没找到 "{sub}"')
    else:
        print(f'首次出现位置: {pos}（下标）')
    print(f'出现次数    : {text.count(sub)}')
    print(f'是否以它开头: {text.startswith(sub)}')
    print(f'是否以它结尾: {text.endswith(sub)}')

    # ---- 替换 ----
    print()
    print('=== 替换 ===')
    new = input('替换成什么（直接回车跳过）: ')
    if new != '':
        print('替换后:', text.replace(sub, new))
        print('只替换1次:', text.replace(sub, new, 1))

    # ---- 分割与连接 ----
    print()
    print('=== 分割 / 连接 ===')
    sep = input('请输入分隔符（直接回车用空格）: ') or ' '
    parts = text.split(sep)
    print('分割结果:', parts)
    print('用 - 连接:', '-'.join(parts))
    print('用空串连接:', ''.join(parts))


if __name__ == '__main__':
    main()
