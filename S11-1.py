"""文件操作实验 1：创建文本文件写入若干行，再分别用 read/readline/readlines 读取"""

from pathlib import Path

DATA_DIR = Path(__file__).parent / 'file_demo'
DEMO_TXT = DATA_DIR / 'demo.txt'

LINES = [
    '第一行：Python 文件操作实验',
    'Second line: open() returns a file object',
    '第三行：写入时需要指定 encoding="utf-8"',
    'Fourth line: remember to close the file',
]


def main():
    DATA_DIR.mkdir(exist_ok=True)

    print('=== 1. 写入文件 ===')
    f = open(DEMO_TXT, 'w', encoding='utf-8')
    f.write('\n'.join(LINES) + '\n')
    f.close()
    print(f'已写入 {len(LINES)} 行到 {DEMO_TXT}，closed = {f.closed}')

    print('\n=== 2. read()：一次读完整文件 ===')
    f = open(DEMO_TXT, 'r', encoding='utf-8')
    content = f.read()
    f.close()
    print(content.rstrip())
    print(f'  共 {len(content)} 个字符，closed = {f.closed}')

    print('\n=== 3. readline()：每次读一行 ===')
    f = open(DEMO_TXT, 'r', encoding='utf-8')
    n = 0
    while True:
        line = f.readline()
        if not line:
            break
        n += 1
        print(f'  第{n}行: {line.rstrip()}')
    f.close()

    print('\n=== 4. readlines()：一次读成列表 ===')
    f = open(DEMO_TXT, 'r', encoding='utf-8')
    lines = f.readlines()
    f.close()
    print('  lines 的类型:', type(lines).__name__, '长度:', len(lines))
    for i, line in enumerate(lines, 1):
        print(f'  {i}: {line!r}')

    print('\n=== 5. 编码说明 ===')
    print('  读写时都指定 encoding="utf-8"，否则 Windows 默认 GBK 可能乱码。')


if __name__ == '__main__':
    main()
