
def F(n):
    if n <= 7: return n
    return G(n - 3) * 3

def G(n):
    if n <= 7: return n
    return G(n - 1) + 4

print(F(43000))