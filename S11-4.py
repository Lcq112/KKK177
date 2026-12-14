"""文件操作实验 4：复制文本文件，并比较源文件与目标文件的内容"""

import hashlib
from pathlib import Path

DATA_DIR = Path(__file__).parent / 'file_demo'
SRC = DATA_DIR / 'copy_src.txt'
DST = DATA_DIR / 'copy_dst.txt'


def make_src():
    DATA_DIR.mkdir(exist_ok=True)
    SRC.write_text(
        'Python 文件操作\n'
        '第二行：复制与比较\n'
        'Line three: copy and compare\n',
        encoding='utf-8',
    )


def main():
    if not SRC.exists():
        make_src()
    print(f'源文件：{SRC}')

    # 复制：逐行读出再写入
    with open(SRC, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    with open(DST, 'w', encoding='utf-8') as g:
        g.writelines(lines)

    src_text = SRC.read_text(encoding='utf-8')
    dst_text = DST.read_text(encoding='utf-8')
    print(f'目标文件：{DST}')

    print('\n=== 比较内容 ===')
    print('文本完全相同 :', src_text == dst_text)
    print('源文件字符数 :', len(src_text), ' 目标文件字符数 :', len(dst_text))
    print('源文件行数   :', len(src_text.splitlines()),
          ' 目标文件行数   :', len(dst_text.splitlines()))

    src_md5 = hashlib.md5(SRC.read_bytes()).hexdigest()
    dst_md5 = hashlib.md5(DST.read_bytes()).hexdigest()
    print('源文件 MD5   :', src_md5)
    print('目标文件 MD5 :', dst_md5)
    print('字节级相同   :', src_md5 == dst_md5)

    # 故意改一个字，演示“不同”
    with open(DST, 'a', encoding='utf-8') as g:
        g.write('额外追加的一行\n')
    new_text = DST.read_text(encoding='utf-8')
    print('\n=== 修改目标文件后再比较 ===')
    print('文本相同 :', src_text == new_text)
    print('源文件行数:', len(src_text.splitlines()),
          ' 目标文件行数:', len(new_text.splitlines()))


if __name__ == '__main__':
    main()
