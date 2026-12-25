f = open("17-1.txt")
a = []
for elem in f:
    a.append(int(elem.strip()))

minn = max(a)
for elem in a:
    if elem < minn and elem%7 == 0 and elem > 0:
        minn = elem

count = 0
print(minn)
maxx = -1000000
for i in range(0, len(a) - 1 ):
    summ = a[i] + a[i+1]
    if summ < minn:
        count += 1
        if summ > maxx:
            maxx = summ

print(count)
print(maxx)