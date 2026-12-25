def G(n):
    if n<10:
        return n+10
    if n >= 10:
        return G(n-3) + 2

def F(n):
    return G(n) + G(n-1) + G(n-2) + G(n-3)
print(G(2026) * F(2025))