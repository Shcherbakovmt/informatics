import sys

sys.setrecursionlimit(10000000)
def F(n):
    return n + 3 + F(n - 2) if n > 5 else 1000


# [F(_) for _ in range(5, 53100)]

print(3 * F(530800) - (F(53078) + F(53076) + F(53074)))