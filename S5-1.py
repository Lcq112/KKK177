from functools import reduce

# 输入示例：[{1,2,3},{3,4},{5}]
data = eval(input("请输入包含若干集合的列表："))
result = reduce(lambda x, y: x | y, data)
print("并集为：", result)
