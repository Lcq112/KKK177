"""函数实验 5：编写并测试装饰器，观察函数执行前后的输出"""

import functools
import time


def logger(func):
    """最基础的装饰器：在调用前后各打印一行。"""

    @functools.wraps(func)              # 保留原函数的名字和文档字符串
    def wrapper(*args, **kwargs):
        print(f'  → 调用 {func.__name__}(args={args}, kwargs={kwargs})')
        result = func(*args, **kwargs)
        print(f'  ← 返回 {result!r}')
        return result

    return wrapper


def timer(func):
    """统计执行耗时。"""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        cost = time.perf_counter() - start
        print(f'  [{func.__name__}] 耗时 {cost * 1000:.2f} ms')
        return result

    return wrapper


def count_calls(func):
    """把调用次数记录在包装函数上。"""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return func(*args, **kwargs)

    wrapper.calls = 0
    return wrapper


def repeat(times=2):
    """带参数的装饰器：外面要再包一层。"""

    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            result = None
            for _ in range(times):
                result = func(*args, **kwargs)
            return result

        return wrapper

    return decorator


# ---------------------------------------------------------------- 被装饰的函数
@logger
def add(a, b=0):
    return a + b


@timer
def slow_sum(n):
    return sum(i * i for i in range(n))


@count_calls
def ping():
    return 'pong'


@repeat(times=3)
def shout(text):
    print(f'  {text.upper()}')
    return text.upper()


def plain(x):
    """没有装饰器的原函数，用来对比 __name__ 是否被改变。"""
    return x


@logger
def decorated(x):
    """被装饰的函数。"""
    return x * 2


def main():
    print('=== 1. 基础装饰器：观察调用前后 ===')
    add(3, 5)
    add(1)

    print('\n=== 2. 计时装饰器 ===')
    slow_sum(1000)
    slow_sum(100000)

    print('\n=== 3. 计数装饰器 ===')
    for _ in range(3):
        ping()
    print(f'  ping 一共被调用了 {ping.calls} 次')

    print('\n=== 4. 带参数的装饰器 ===')
    shout('hello')

    print('\n=== 5. functools.wraps 的作用 ===')
    print(f'  plain.__name__     = {plain.__name__!r}')
    print(f'  decorated.__name__ = {decorated.__name__!r}   ← 名字和文档都还在')
    print(f'  decorated.__doc__  = {decorated.__doc__!r}')

    print('\n=== 6. 执行顺序示意 ===')
    print('  调用 add(3,5) 时：')
    add(3, 5)


if __name__ == '__main__':
    main()
