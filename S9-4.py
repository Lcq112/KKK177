"""函数实验 4：用 lambda 配合 map()、filter()、reduce() 处理列表"""

from functools import reduce

NUMBERS = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]
WORDS = ['Python', 'C', 'Java', 'Go', 'Rust', 'C++']


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def main():
    print('原始数据：', NUMBERS)
    print('单词列表：', WORDS)

    print('\n=== 1. map()：逐个变换 ===')
    squares = list(map(lambda x: x ** 2, NUMBERS))
    print('  平方      :', squares)
    celsius = [0, 12, 25, 37, 100]
    fahrenheit = list(map(lambda c: round(c * 9 / 5 + 32, 1), celsius))
    print('  摄氏→华氏 :', list(zip(celsius, fahrenheit)))
    lengths = list(map(len, WORDS))       # 直接传内置函数，不用 lambda
    print('  单词长度  :', dict(zip(WORDS, lengths)))

    print('\n=== 2. filter()：按条件筛选 ===')
    evens = list(filter(lambda x: x % 2 == 0, NUMBERS))
    odds = list(filter(lambda x: x % 2 == 1, NUMBERS))
    primes = list(filter(is_prime, NUMBERS))
    long_words = list(filter(lambda w: len(w) > 3, WORDS))
    print('  偶数      :', evens)
    print('  奇数      :', odds)
    print('  其中的素数:', primes)
    print('  长度>3 的词:', long_words)

    print('\n=== 3. reduce()：两两累积 ===')
    total = reduce(lambda a, b: a + b, NUMBERS)
    product = reduce(lambda a, b: a * b, NUMBERS)
    biggest = reduce(lambda a, b: a if a > b else b, NUMBERS)
    joined = reduce(lambda a, b: f'{a}-{b}', WORDS)
    print('  求和      :', total)
    print('  求积      :', product)
    print('  最大值    :', biggest)
    print('  字符串拼接:', joined)
    print('  带初始值  :', reduce(lambda a, b: a + b, NUMBERS, 100))

    print('\n=== 4. 组合使用 ===')
    # 先平方，再筛出大于 10 的，最后求和
    result = reduce(
        lambda a, b: a + b,
        filter(lambda x: x > 10, map(lambda x: x ** 2, NUMBERS)),
        0,
    )
    print('  平方 → 取>10 → 求和 :', result)

    # 各单词首字母拼成一个缩写
    acronym = reduce(lambda a, w: a + w[0].upper(), WORDS, '')
    print('  单词首字母缩写      :', acronym)

    print('\n=== 5. 与推导式对比（更推荐） ===')
    print('  map  等价 :', [x ** 2 for x in NUMBERS])
    print('  filter 等价:', [x for x in NUMBERS if x % 2 == 0])
    print('  reduce 等价:', sum(NUMBERS))
    print('  说明：推导式通常更快更好读；reduce 适合「两两合并」这类无法直接推导的操作。')


if __name__ == '__main__':
    main()
