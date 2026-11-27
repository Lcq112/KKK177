for n in range(1, 10000):
    s = str(n)
    length = len(s)
    total = 0
    for ch in s:
        digit = int(ch)
        total += digit ** length
    if total == n:
        print(n)
