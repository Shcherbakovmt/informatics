def f(x,y):
    if x == y:
        return 1
    if x > y:
        return 0
    if '2' in str(x):
        return 0
    return f(x+1, y) + f(x * 2, y)

print(f(3, 36))