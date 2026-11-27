# 初始化计数
you = 0
liang = 0
zhong = 0
jige = 0
buji = 0
cnt = 0

while cnt < 10:
    s = int(input("请输入成绩，输入-1结束："))
    if s == -1:
        break
    cnt = cnt + 1
    if s >= 90:
        you += 1
    elif s >= 80:
        liang += 1
    elif s >= 70:
        zhong += 1
    elif s >= 60:
        jige += 1
    else:
        buji += 1

print("优：", you)
print("良：", liang)
print("中：", zhong)
print("及格：", jige)
print("不及格：", buji)
