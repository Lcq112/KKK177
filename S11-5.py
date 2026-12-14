"""文件操作实验 5：用 with 语句改写前四个程序，观察文件自动关闭"""

from pathlib import Path

DATA_DIR = Path(__file__).parent / 'file_demo'
TXT = DATA_DIR / 'with_demo.txt'


def main():
    DATA_DIR.mkdir(exist_ok=True)
    lines = ['第一行：使用 with 语句', 'Second line: context manager', '第三行结束']

    print('=== 1. with 写入并观察自动关闭 ===')
    with open(TXT, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')
        print('  with 块内部：closed =', f.closed)

    print('  with 块外部：closed =', f.closed, '（自动关闭）')

    print('\n=== 2. with 读取并统计 ===')
    with open(TXT, 'r', encoding='utf-8') as f:
        content = f.read()
        print('  块内 closed =', f.closed, ' 字符数 =', len(content))
    print('  块外 closed =', f.closed, ' 行数 =', len(content.splitlines()))

    print('\n=== 3. with 追加 ===')
    with open(TXT, 'a', encoding='utf-8') as f:
        f.write('第四行：追加的内容\n')

    print('\n=== 4. with 复制与比较 ===')
    copy_path = DATA_DIR / 'with_demo_copy.txt'
    with open(TXT, 'r', encoding='utf-8') as src:
        with open(copy_path, 'w', encoding='utf-8') as dst:
            for line in src:
                dst.write(line)
    a = TXT.read_text(encoding='utf-8')
    b = copy_path.read_text(encoding='utf-8')
    print('  复制后内容相同：', a == b)
    print('  源文件行数：', len(a.splitlines()), ' 目标文件行数：', len(b.splitlines()))

    print('\n=== 5. 关闭后再操作会报错 ===')
    with open(TXT, 'r', encoding='utf-8') as f:
        f.read()
    try:
        f.read()
    except ValueError as exc:
        print('  关闭后 read() →', exc)

    print('\n=== 6. 对比：不用 with 需要手动 close ===')
    g = open(TXT, 'r', encoding='utf-8')
    print('  手动关闭前 closed =', g.closed)
    g.close()
    print('  手动关闭后 closed =', g.closed)

    print('\n结论：with 退出代码块时会自动调用 close()，即使中途抛异常也会关闭。')


if __name__ == '__main__':
    main()
