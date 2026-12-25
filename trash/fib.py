summ = [1,1]
n = int(input())
for i in range(2, n):
    summ.append(summ[i-1] + summ[i-2])
print(summ)