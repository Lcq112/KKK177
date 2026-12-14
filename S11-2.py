"""文件操作实验 2：统计文本文件的行数、字符数和单词数"""

from pathlib import Path

DATA_DIR = Path(__file__).parent / 'file_demo'
STAT_TXT = DATA_DIR / 'stats.txt'


def make_sample():
    DATA_DIR.mkdir(exist_ok=True)
    text = (
        'Python is a popular programming language.\n'
        'It is easy to learn and widely used.\n'
        '文件操作包括读取、写入和追加。\n'
        'Remember to close the file when done.\n'
    )
    STAT_TXT.write_text(text, encoding='utf-8')


def main():
    if not STAT_TXT.exists():
        make_sample()
    print(f'数据文件：{STAT_TXT}')

    with open(STAT_TXT, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    content = ''.join(lines)
    line_count = len(lines)
    char_count = len(content)
    word_count = len(content.split())

    print(f'行数   : {line_count}')
    print(f'字符数 : {char_count}')
    print(f'单词数 : {word_count}（按空白分隔的块计数）')

    print('\n逐行统计：')
    for i, line in enumerate(lines, 1):
        print(f'  第{i}行: {len(line):>3} 字符, {len(line.split()):>2} 个词 | {line.rstrip()}')

    print('\n说明：')
    print('  行数用 len(readlines())；字符数用 len(整个字符串)；')
    print('  单词数用 split() 按任意空白切分，中文句子会被算作一个“词”。')


if __name__ == '__main__':
    main()
