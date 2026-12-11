"""面向对象实验 4：__str__、__len__ 与简单的运算符重载"""


class Playlist:
    """歌单：可以看长度、打印、相加、比较、取下标、遍历。"""

    def __init__(self, name, songs=None):
        self.name = name
        self.songs = list(songs) if songs else []

    # ---- 定制对象的“显示” ----
    def __str__(self):
        return f'歌单《{self.name}》共 {len(self.songs)} 首'

    def __repr__(self):
        return f'Playlist({self.name!r}, {self.songs!r})'

    # ---- 定制 len() ----
    def __len__(self):
        return len(self.songs)

    # ---- 定制 + 运算 ----
    def __add__(self, other):
        if not isinstance(other, Playlist):
            return NotImplemented
        return Playlist(f'{self.name}+{other.name}', self.songs + other.songs)

    # ---- 定制 == 比较 ----
    def __eq__(self, other):
        if not isinstance(other, Playlist):
            return NotImplemented
        return set(self.songs) == set(other.songs)

    # ---- 定制 [] 下标与 for 遍历 ----
    def __getitem__(self, index):
        return self.songs[index]

    def __contains__(self, song):
        return song in self.songs


class Clock:
    """时钟：演示算术运算符重载（分秒进位）。"""

    def __init__(self, minute=0, second=0):
        self.minute = minute
        self.second = second

    def __str__(self):
        return f'{self.minute:02d}:{self.second:02d}'

    def __add__(self, other):
        if not isinstance(other, Clock):
            return NotImplemented
        total = self.second + other.second
        minute = self.minute + other.minute + total // 60
        return Clock(minute, total % 60)

    def __lt__(self, other):
        return (self.minute, self.second) < (other.minute, other.second)


def main():
    a = Playlist('通勤', ['晴天', '稻香'])
    b = Playlist('睡前', ['小情歌'])

    print('=== 1. __str__ 与 __len__ ===')
    print(' ', str(a))
    print('  长度：', len(a), len(b))
    print('  print 直接打印对象：', a)
    print('  repr：', repr(a))

    print('\n=== 2. __add__ 运算符重载 ===')
    c = a + b
    print('  a + b =', c)
    print('  合并后的曲目：', c.songs)

    print('\n=== 3. __eq__ 比较 ===')
    d = Playlist('另一份', ['稻香', '晴天'])
    print('  a == d ?', a == d, '（顺序不同但内容相同）')
    print('  a == b ?', a == b)

    print('\n=== 4. __getitem__ 与 __contains__ ===')
    print('  a[0] =', a[0], '| "稻香" in a ?', '稻香' in a, '| "告白气球" in a ?', '告白气球' in a)
    print('  for 循环遍历：')
    for i, song in enumerate(a, 1):
        print(f'    {i}. {song}')

    print('\n=== 5. Clock 的运算符重载 ===')
    t1 = Clock(1, 50)
    t2 = Clock(2, 30)
    print('  t1 =', t1, ' t2 =', t2)
    print('  t1 + t2 =', t1 + t2, '（秒进位到分）')
    print('  t1 < t2 ?', t1 < t2, ' t2 < t1 ?', t2 < t1)
    print('  排序结果：', [str(t) for t in sorted([t2, t1])])


if __name__ == '__main__':
    main()
