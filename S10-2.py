"""面向对象实验 2：父类与子类，演示继承和方法重写"""


class Animal:
    """父类：所有动物都有名字，都能发出声音。"""

    def __init__(self, name):
        self.name = name

    def speak(self):
        return f'{self.name} 发出声音'

    def intro(self):
        return f'我是 {self.name}'


class Dog(Animal):
    """子类：重写 speak()，并新增自己的方法。"""

    def __init__(self, name, breed='中华田园犬'):
        super().__init__(name)          # 调用父类初始化，复用 name 属性
        self.breed = breed

    def speak(self):                     # 方法重写
        return f'{self.name} 汪汪叫'

    def fetch(self):
        return f'{self.name} 把球叼回来了'


class Cat(Animal):
    def speak(self):
        return f'{self.name} 喵喵叫'


class Account:
    """父类账户：存取款。"""

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError('余额不足')
        self.balance -= amount

    def describe(self):
        return f'{self.owner}：余额 {self.balance:.2f}'


class SavingsAccount(Account):
    """子类：取款需留 100 元保底，并收取 1 元手续费。"""

    def __init__(self, owner, balance=0, rate=0.03):
        super().__init__(owner, balance)
        self.rate = rate

    def withdraw(self, amount):          # 重写：先加约束，再复用父类逻辑
        if self.balance - amount < 100:
            raise ValueError('储蓄账户需保留 100 元保底')
        super().withdraw(amount + 1)     # 手续费

    def add_interest(self):
        self.balance *= (1 + self.rate)

    def describe(self):
        return f'{self.owner}（储蓄）：余额 {self.balance:.2f}，年利率 {self.rate:.0%}'


def main():
    print('=== 1. 父类与子类 ===')
    animals = [Animal('动物'), Dog('旺财'), Cat('咪咪')]
    for a in animals:
        print(f'  {type(a).__name__:<6}{a.intro()}   {a.speak()}')

    print('\n=== 2. 子类新增的属性与方法 ===')
    dog = Dog('旺财', '金毛')
    print(' ', dog.speak(), '|', dog.fetch(), '| 品种：', dog.breed)
    print('  继承自父类的方法 intro() 仍然可用：', dog.intro())

    print('\n=== 3. 重写父类方法后行为变化 ===')
    normal = Account('李雷', 1000)
    saving = SavingsAccount('韩梅梅', 1000, 0.03)

    normal.withdraw(950)
    print(' ', normal.describe(), '（普通账户可取到接近 0）')

    try:
        saving.withdraw(950)
    except ValueError as exc:
        print(' ', saving.describe(), '→', exc)

    saving.deposit(500)
    saving.add_interest()
    print(' ', saving.describe(), '（存入并计息后）')

    print('\n=== 4. 方法解析顺序 ===')
    print('  SavingsAccount.__mro__：')
    for cls in SavingsAccount.__mro__:
        print('   ', cls.__name__)


if __name__ == '__main__':
    main()
