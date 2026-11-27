import random
num = random.randint(1, 100)
max_time = 5
for i in range(max_time):
    guess = int(input(f"还有{max_time-i}次机会，请猜一个1-100之间的数字："))
    if guess == num:
        print("恭喜你，猜对了！")
        break
    elif guess > num:
        print("太大了！")
    else:
        print("太小了！")
else:
    # for的else：循环正常跑完、没有break才执行
    print(f"次数用完，游戏结束！正确数字是：{num}")
import random
num = random.randint(1, 100)
max_time = 5
for i in range(max_time):
    guess = int(input(f"还有{max_time-i}次机会，请猜一个1-100之间的数字："))
    if guess == num:
        print("恭喜你，猜对了！")
        break
    elif guess > num:
        print("太大了！")
    else:
        print("太小了！")
else:
    # for的else：循环正常跑完、没有break才执行
    print(f"次数用完，游戏结束！正确数字是：{num}")
