def f(x,y):
    if x == y:
        return 1
    if x < y:
        return 0
    if x == 61 or x == 122:
        return 0

    return f((x+1)//2, y) + f(x-7, y)


print(f(300,40))

