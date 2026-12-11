"""面向对象实验 1：定义类、创建对象并测试"""


class Student:
    """学生：姓名、学号、成绩列表。"""

    def __init__(self, name, sid, scores=None):
        self.name = name
        self.sid = sid
        self.scores = list(scores) if scores else []

    def add_score(self, score):
        if not 0 <= score <= 100:
            raise ValueError('成绩必须在 0~100 之间')
        self.scores.append(score)

    @property
    def average(self):
        return sum(self.scores) / len(self.scores) if self.scores else 0.0

    def is_pass(self):
        return self.average >= 60

    def summary(self):
        state = '及格' if self.is_pass() else '不及格'
        return f'{self.name}({self.sid}) 共 {len(self.scores)} 门，平均 {self.average:.1f}，{state}'


class BankAccount:
    """银行账户：户名、余额，支持存取款。"""

    def __init__(self, owner, balance=0):
        if balance < 0:
            raise ValueError('开户余额不能为负')
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError('存款金额必须为正')
        self.balance += amount
        return self.balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError('取款金额必须为正')
        if amount > self.balance:
            raise ValueError('余额不足')
        self.balance -= amount
        return self.balance

    def summary(self):
        return f'{self.owner} 的账户余额：{self.balance:.2f} 元'


def main():
    print('=== 1. Student 对象 ===')
    s1 = Student('李雷', '2024001', [88, 92, 76])
    s2 = Student('韩梅梅', '2024002')
    print(' ', s1.summary())
    print(' ', s2.summary())

    s1.add_score(100)
    s2.add_score(55)
    s2.add_score(48)
    print('  追加成绩后：')
    print(' ', s1.summary())
    print(' ', s2.summary())

    print('  非法成绩：')
    try:
        s1.add_score(120)
    except ValueError as exc:
        print('   ', exc)

    print('\n=== 2. BankAccount 对象 ===')
    acc = BankAccount('李雷', 1000)
    print(' ', acc.summary())
    acc.deposit(500)
    print('  存入 500 →', acc.summary())
    acc.withdraw(300)
    print('  取出 300 →', acc.summary())

    print('  异常情形：')
    for amount in (0, -100, 99999):
        try:
            acc.withdraw(amount)
        except ValueError as exc:
            print(f'   取 {amount} → {exc}')

    print('\n=== 3. 两个对象互相独立 ===')
    a = BankAccount('甲', 100)
    b = BankAccount('乙', 100)
    a.deposit(50)
    print(' ', a.summary())
    print(' ', b.summary(), ' ← 乙的余额不受影响')


if __name__ == '__main__':
    main()
