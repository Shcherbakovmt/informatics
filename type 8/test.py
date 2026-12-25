from itertools import product
count =0
for w in product('0123456789ABCDEF', repeat=8):
    print(w)
    print(w.count("0"))
    break