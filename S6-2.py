you = 0
liang = 0
zhong = 0
jige = 0
buji = 0
count = 0

while count < 10:
    score = int(input("请输入成绩，输入-1结束："))
    if score == -1:
        break
    count += 1
    if score >= 90:
        you += 1
    elif score >= 80:
        liang += 1
    elif score >= 70:
        zhong += 1
    elif score >= 60:
        jige += 1
    else:
        buji += 1

print(f"优：{you}，良：{liang}，中：{zhong}，及格：{jige}，不及格：{buji}")

