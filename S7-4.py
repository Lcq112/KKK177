"""题目4：用 f-string 格式化输出学生信息表（简单报表）。"""

STUDENTS = [
    {'name': '张三', 'sid': '2024001', 'score': 92.5},
    {'name': '李四', 'sid': '2024002', 'score': 78.0},
    {'name': '王五', 'sid': '2024003', 'score': 65.5},
    {'name': '赵六', 'sid': '2024004', 'score': 88.0},
]


def level(score):
    if score >= 90:
        return 'A'
    if score >= 80:
        return 'B'
    if score >= 70:
        return 'C'
    if score >= 60:
        return 'D'
    return 'E'


def main():
    line = '-' * 44
    print(line)
    print(f"{'姓名':<6}{'学号':<12}{'成绩':>8}{'等级':>8}")
    print(line)

    total = 0
    for st in STUDENTS:
        score = st['score']
        total += score
        print(f"{st['name']:<6}{st['sid']:<12}{score:>8.1f}{level(score):>8}")

    print(line)
    avg = total / len(STUDENTS)
    print(f"{'平均分':<6}{'':<12}{avg:>8.1f}")
    print(f"{'最高分':<6}{'':<12}{max(s['score'] for s in STUDENTS):>8.1f}")
    print(f"{'最低分':<6}{'':<12}{min(s['score'] for s in STUDENTS):>8.1f}")
    print(line)
    print(f'共 {len(STUDENTS)} 名学生，及格 {sum(1 for s in STUDENTS if s["score"] >= 60)} 人')


if __name__ == '__main__':
    main()
