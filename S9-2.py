"""函数实验 2：默认参数、关键字参数、可变参数 *args 和 **kwargs"""


def greet(name, greeting='你好', punct='！'):
    """默认参数：调用时可以只传 name。"""
    return f'{greeting}，{name}{punct}'


def make_profile(name, age, *, city='未知', job='学生'):
    """星号后面的是「仅关键字参数」，只能用 city=... 的方式传。"""
    return f'{name} | {age} 岁 | {city} | {job}'


def total(*args):
    """*args 把任意个位置参数收成元组。"""
    print(f'  收到 {len(args)} 个位置参数：{args}')
    return sum(args)


def show_info(**kwargs):
    """**kwargs 把任意个关键字参数收成字典。"""
    print(f'  收到 {len(kwargs)} 个关键字参数：{kwargs}')
    return '，'.join(f'{k}={v}' for k, v in kwargs.items())


def mixed(a, b, *args, sep='-', **kwargs):
    """位置、可变位置、仅关键字、可变关键字，四种混用。"""
    parts = [str(a), str(b)] + [str(x) for x in args]
    return sep.join(parts), sep, kwargs


def add_item(item, box=None):
    """可变默认参数的正确写法：用 None 占位，进函数再建列表。"""
    if box is None:
        box = []
    box.append(item)
    return box


def add_item_bug(item, box=[]):
    """反面教材：默认值只在定义时创建一次，会在多次调用间共享。"""
    box.append(item)
    return box


def main():
    print('=== 1. 默认参数 ===')
    print(' ', greet('李雷'))
    print(' ', greet('李雷', '早上好'))
    print(' ', greet('李雷', punct='。'))

    print('\n=== 2. 仅关键字参数 ===')
    print(' ', make_profile('韩梅梅', 20))
    print(' ', make_profile('韩梅梅', 20, city='济南', job='实习生'))

    print('\n=== 3. *args ===')
    print(' 合计 =', total())
    print(' 合计 =', total(1, 2, 3))
    print(' 合计 =', total(*range(1, 11)))     # 用 * 把列表/range 拆成多个参数

    print('\n=== 4. **kwargs ===')
    show_info(name='张三', age=19, major='计算机')
    show_info()
    params = {'host': 'localhost', 'port': 8080}
    print(' ', show_info(**params))            # 用 ** 把字典拆成关键字参数

    print('\n=== 5. 四种参数混用 ===')
    joined, sep, rest = mixed(1, 2, 3, 4, sep='+', note='混合调用')
    print(f'  拼接={joined}  分隔符={sep}  剩余={rest}')

    print('\n=== 6. 可变默认参数的坑 ===')
    print('  错误写法：')
    print('    add_item_bug(1) →', add_item_bug(1))
    print('    add_item_bug(2) →', add_item_bug(2), '  ← 上次的元素还在！')
    print('  正确写法：')
    print('    add_item(1) →', add_item(1))
    print('    add_item(2) →', add_item(2))


if __name__ == '__main__':
    main()
