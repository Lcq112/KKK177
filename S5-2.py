# 输入首项、公比、项数n，并用int()转换
a = int(input("请输入首项："))
q = int(input("请输入公比："))
n = int(input("请输入自然数n："))

# 等比数列求和公式：Sn = a*(q**n - 1)/(q - 1)  (q≠1)
s = a * (q ** n - 1) / (q - 1)
print("前n项和为：", s)
