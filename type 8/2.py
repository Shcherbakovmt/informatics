from itertools import product
n = 0
for i in product("ABX", repeat=6):
    s = "".join(i)
    if s.count("X") == 1:
        n += 1
print(n)
