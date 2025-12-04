for n in range(10, 1001):
    a = True

    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            a = False
            break

    if a:
        print(n)
