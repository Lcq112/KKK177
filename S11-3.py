"""文件操作实验 3：把用户输入的内容追加到文件末尾

以空行结束输入；文件不存在时会自动新建。
"""

from pathlib import Path

APPEND_TXT = Path(__file__).parent / 'file_demo' / 'append.txt'


def main():
    APPEND_TXT.parent.mkdir(exist_ok=True)
    print('请输入要追加的内容，每行一条，直接回车结束：')

    added = 0
    f = open(APPEND_TXT, 'a', encoding='utf-8')
    try:
        while True:
            text = input('  > ')
            if text == '':
                break
            f.write(text + '\n')
            added += 1
    except EOFError:
        pass
    finally:
        f.close()

    print(f'\n本次追加了 {added} 行，文件现在是：')
    with open(APPEND_TXT, 'r', encoding='utf-8') as g:
        print(g.read().rstrip('\n') or '（空）')


if __name__ == '__main__':
    main()
