def reverse():
    a = []

    for _ in range(10):
        num = int(input())
        a.append(num)

    a.reverse()

    return a

b = reverse()
print(b)
