"""函数实验 1：定义函数实现最大值、素数判断、阶乘、斐波那契数列"""


def my_max(values):
    """不用内置 max()，自己遍历求最大值。空序列返回 None。"""
    if not values:
        return None
    biggest = values[0]
    for v in values[1:]:
        if v > biggest:
            biggest = v
    return biggest


def is_prime(n):
    """试除法：只需试到 sqrt(n)。≤1 不是素数。"""
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def factorial(n):
    """迭代版阶乘，避免递归深度限制。"""
    if n < 0:
        raise ValueError('阶乘只对非负整数有定义')
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def fibonacci(n):
    """返回前 n 项斐波那契数列。"""
    seq = []
    a, b = 0, 1
    for _ in range(n):
        seq.append(a)
        a, b = b, a + b
    return seq


def main():
    print('=== 1. 最大值 ===')
    for data in ([3, 1, 4, 1, 5, 9, 2, 6], [-5, -2, -9], [7], []):
        print(f'  my_max({data}) = {my_max(data)}')

    print('\n=== 2. 素数判断 ===')
    nums = list(range(2, 31))
    primes = [n for n in nums if is_prime(n)]
    print('  2~30 之间的素数：', primes)
    for n in (1, 2, 9, 17, 25, 97):
        print(f'  is_prime({n:>2}) = {is_prime(n)}')

    print('\n=== 3. 阶乘 ===')
    for n in range(0, 11):
        print(f'  {n}! = {factorial(n)}')

    print('\n=== 4. 斐波那契数列 ===')
    print('  前 12 项：', fibonacci(12))
    print('  前 1 项 ：', fibonacci(1))
    print('  前 0 项 ：', fibonacci(0))

    print('\n=== 5. 边界与异常 ===')
    try:
        factorial(-3)
    except ValueError as exc:
        print('  factorial(-3) →', exc)


if __name__ == '__main__':
    main()
