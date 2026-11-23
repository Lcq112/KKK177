s = input("请输入字符串：")
freq = {}
for c in s:
    if c.isalnum():  # 判断是否为字母或数字
        if c in freq:
            freq[c] += 1
        else:
            freq[c] = 1
print(freq)
