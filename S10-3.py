"""面向对象实验 3：不同子类对象调用同名方法，观察多态"""

import math


class Shape:
    """父类：只定义接口，不实现具体面积。"""

    name = '形状'

    def area(self):
        raise NotImplementedError('子类必须实现 area()')

    def describe(self):
        # 父类只调用 area()，具体算多大由子类决定 —— 这就是多态
        return f'{self.name:<6}面积 = {self.area():.2f}'


class Circle(Shape):
    name = '圆形'

    def __init__(self, r):
        self.r = r

    def area(self):
        return math.pi * self.r ** 2


class Rectangle(Shape):
    name = '矩形'

    def __init__(self, w, h):
        self.w, self.h = w, h

    def area(self):
        return self.w * self.h


class Triangle(Shape):
    name = '三角形'

    def __init__(self, a, b, c):
        self.a, self.b, self.c = a, b, c

    def area(self):
        p = (self.a + self.b + self.c) / 2
        return math.sqrt(p * (p - self.a) * (p - self.b) * (p - self.c))


class Duck:
    """不是 Shape 的子类，但同样实现了 area()，也能被统一处理。"""

    name = '鸭子类型'

    def __init__(self, n):
        self.n = n

    def area(self):
        return self.n


def total_area(items):
    """只要对象有 area() 就能求和，与具体类型无关。"""
    return sum(item.area() for item in items)


def main():
    shapes = [Circle(2), Rectangle(3, 4), Triangle(3, 4, 5)]

    print('=== 1. 同一段代码，不同结果 ===')
    for s in shapes:
        print(' ', s.describe(), '|', type(s).__name__)

    print('\n=== 2. 循环里调用同名方法 ===')
    for s in shapes:
        # 这里没有任何 if/elif 判断类型，行为由对象的实际类型决定
        print(f'  {type(s).__name__:<10}area() → {s.area():.2f}')

    print('\n=== 3. 多态让调用方不必关心类型 ===')
    print(f'  三个图形总面积：{total_area(shapes):.2f}')
    print('  逐个累加的过程：')
    acc = 0
    for s in shapes:
        acc += s.area()
        print(f'    + {type(s).__name__:<10}{s.area():>7.2f}  累计 {acc:.2f}')

    print('\n=== 4. 鸭子类型 ===')
    mixed = shapes + [Duck(10)]
    print(f'  加入一个不是 Shape 子类的对象后，总面积：{total_area(mixed):.2f}')
    print('  说明：Python 不检查类型，只检查“有没有 area() 这个方法”。')

    print('\n=== 5. 与“按类型分派”的写法对比 ===')
    def area_by_type(s):
        if isinstance(s, Circle):
            return math.pi * s.r ** 2
        elif isinstance(s, Rectangle):
            return s.w * s.h
        elif isinstance(s, Triangle):
            return s.area()
        return 0
    print('  isinstance 分支的结果：', [round(area_by_type(s), 2) for s in shapes])
    print('  每新增一种图形都要改这个函数，而多态写法完全不用改。')

    print('\n=== 6. 父类接口约束 ===')
    try:
        Shape().area()
    except NotImplementedError as exc:
        print(' ', exc)


if __name__ == '__main__':
    main()
