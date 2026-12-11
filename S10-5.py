"""面向对象实验 5（综合）：小型图书管理系统

设计要点：
  Book       —— 一本书的数据与行为（__str__、库存判断）
  Member     —— 读者，记录借阅情况
  Library    —— 管理书籍与借还，对外提供查询和统计
  LibraryError —— 自定义异常，区分“书不存在”“库存不足”等情况
"""


class LibraryError(Exception):
    """图书管理系统的业务异常。"""


class Book:
    def __init__(self, isbn, title, author, total=1):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.total = total
        self.borrowed = 0

    @property
    def available(self):
        return self.total - self.borrowed

    def __str__(self):
        return f'{self.title}／{self.author}（ISBN {self.isbn}）库存 {self.available}/{self.total}'

    def __repr__(self):
        return f'Book({self.isbn!r}, {self.title!r})'

    def __eq__(self, other):
        return isinstance(other, Book) and self.isbn == other.isbn

    def __hash__(self):
        return hash(self.isbn)


class Member:
    def __init__(self, name, max_books=3):
        self.name = name
        self.max_books = max_books
        self.borrowed = []

    def can_borrow(self):
        return len(self.borrowed) < self.max_books

    def __str__(self):
        return f'{self.name}（已借 {len(self.borrowed)}/{self.max_books}）'


class Library:
    def __init__(self, name):
        self.name = name
        self.books = {}
        self.history = []

    def add_book(self, book):
        self.books[book.isbn] = book

    def find(self, keyword):
        return [b for b in self.books.values()
                if keyword in b.title or keyword in b.author]

    def borrow(self, isbn, member):
        book = self.books.get(isbn)
        if book is None:
            raise LibraryError(f'没有这本书：{isbn}')
        if book in member.borrowed:
            raise LibraryError(f'{member.name} 已借过《{book.title}》')
        if book.available <= 0:
            raise LibraryError(f'《{book.title}》已全部借出')
        if not member.can_borrow():
            raise LibraryError(f'{member.name} 已达借阅上限 {member.max_books} 本')

        book.borrowed += 1
        member.borrowed.append(book)
        self.history.append(('借出', member.name, book.title))

    def give_back(self, isbn, member):
        book = self.books.get(isbn)
        if book is None or book not in member.borrowed:
            raise LibraryError('该读者没有借这本书')
        book.borrowed -= 1
        member.borrowed.remove(book)
        self.history.append(('归还', member.name, book.title))

    def statistics(self):
        total = len(self.books)
        out = sum(1 for b in self.books.values() if b.available == 0)
        return f'共 {total} 种图书，其中 {out} 种已全部借出'

    def __len__(self):
        return len(self.books)

    def __str__(self):
        return f'图书馆《{self.name}》藏书 {len(self)} 种'


def main():
    lib = Library('校本部图书馆')
    lib.add_book(Book('9787111543210', 'Python编程从入门到实践', 'Eric Matthes', 2))
    lib.add_book(Book('9787115428028', '流畅的Python', 'Luciano Ramalho', 1))
    lib.add_book(Book('9787121356789', '算法图解', 'Aditya Bhargava', 1))

    alice = Member('李雷')                 # 上限 3 本
    bob = Member('韩梅梅', max_books=1)     # 上限 1 本
    carol = Member('王五', max_books=2)

    print('=== 1. 初始状态 ===')
    print(' ', lib)
    for b in lib.books.values():
        print(' ', b)

    print('\n=== 2. 检索 ===')
    print('  搜“Python”：', [b.title for b in lib.find('Python')])
    print('  搜“算法”  ：', [b.title for b in lib.find('算法')])

    print('\n=== 3. 借书 ===')
    lib.borrow('9787111543210', alice)
    lib.borrow('9787115428028', alice)
    lib.borrow('9787111543210', bob)
    print(' ', alice)
    print(' ', bob)
    print(' ', lib.books['9787111543210'], '← 两本都借出去了')

    print('\n=== 4. 异常处理 ===')
    cases = [
        ('9787000000000', carol, '借一本不存在的书'),
        ('9787111543210', alice, '重复借同一本'),
        ('9787111543210', carol, '库存已为 0'),
        ('9787121356789', bob, '超过借阅上限'),
    ]
    for isbn, member, why in cases:
        try:
            lib.borrow(isbn, member)
        except LibraryError as exc:
            print(f'  {why}：{exc}')

    print('\n=== 5. 还书与库存恢复 ===')
    lib.give_back('9787111543210', alice)
    print(' ', alice)
    print(' ', lib.books['9787111543210'])
    lib.borrow('9787111543210', carol)
    print('  李雷归还后王五借到：', carol)

    print('\n=== 6. 统计 ===')
    print(' ', lib.statistics())
    print('  《算法图解》库存：', lib.books['9787121356789'].available)
    print('\n  借阅流水：')
    for action, who, what in lib.history:
        print(f'    {action} | {who} | {what}')

    print('\n=== 7. 特殊方法 ===')
    print('  len(lib) =', len(lib))
    print('  str(book) =', str(lib.books['9787121356789']))
    print('  两本 ISBN 相同的书相等？',
          Book('9787121356789', '算法图解', 'Aditya Bhargava') == lib.books['9787121356789'])


if __name__ == '__main__':
    main()
