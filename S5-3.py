s = input("请输入一个字符串：")
count_dict = {}

# 遍历字符串统计字符次数
for char in s:
    if char in count_dict:
        count_dict[char] += 1
    else:
        count_dict[char] = 1

# 找次数最多的键值对
max_char = max(count_dict, key=count_dict.get)
max_count = count_dict[max_char]

print(f"出现次数最多的字符是：{max_char}，次数：{max_count}")
