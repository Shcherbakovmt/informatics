n = input()
n = n[::-1]
sum = 0
degree = 0
for i in n:
    sum = sum + int(i) * 2**degree
    degree = degree + 1
print(sum)