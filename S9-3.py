"""函数实验 3：递归完成阶乘和汉诺塔"""

import sys


def factorial_rec(n):
    """递归三要素：终止条件 + 规模缩小 + 结果合并。"""
    if n < 0:
        raise ValueError('阶乘只对非负整数有定义')
    if n <= 1:                  # 终止条件
        return 1
    return n * factorial_rec(n - 1)


def hanoi(n, start='A', middle='B', target='C', moves=None):
    """汉诺塔：把 n 个盘子从 start 经 middle 移到 target。

    步骤分三步：
      1) 把上面 n-1 个从 start 移到 middle；
      2) 把最底下那个从 start 移到 target；
      3) 把 n-1 个从 middle 移到 target。
    """
    if moves is None:
        moves = []
    if n == 0:                  # 终止条件：没有盘子可移
        return moves
    hanoi(n - 1, start, target, middle, moves)
    moves.append(f'{start} → {target}')
    hanoi(n - 1, middle, start, target, moves)
    return moves


def hanoi_count(n):
    """移动次数满足 T(n) = 2*T(n-1) + 1，即 2^n - 1。"""
    return 2 ** n - 1


def depth_test():
    """观察递归深度上限，说明为什么大数阶乘要用迭代。"""
    print(f'  当前解释器的默认递归深度上限：{sys.getrecursionlimit()}')
    for n in (10, 500, 1500):
        try:
            factorial_rec(n)
            print(f'  factorial_rec({n}) 成功')
        except RecursionError:
            print(f'  factorial_rec({n}) 触发 RecursionError ← 递归太深')
        except ValueError as exc:
            print(f'  factorial_rec({n}) 参数错误：{exc}')


def main():
    print('=== 1. 递归阶乘 ===')
    for n in (0, 1, 5, 10):
        print(f'  {n}! = {factorial_rec(n)}')

    print('\n=== 2. 汉诺塔 n=3 的移动步骤 ===')
    moves = hanoi(3)
    for i, step in enumerate(moves, 1):
        print(f'  第 {i} 步：{step}')
    print(f'  共 {len(moves)} 步，公式 2^3-1 = {hanoi_count(3)}')

    print('\n=== 3. 不同盘数的步数 ===')
    for n in range(1, 8):
        print(f'  {n} 个盘子需要 {hanoi_count(n):>3} 步')

    print('\n=== 4. 递归深度限制 ===')
    depth_test()


if __name__ == '__main__':
    main()
