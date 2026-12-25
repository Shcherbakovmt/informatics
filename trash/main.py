k = int(input())
arr = [[0] * k] * k

for x in range(k):
    for y in range(k):
        if x == 0:
            arr[x][y] = 1
print(arr)




# a = []
# for x in range(k):
#     b = []
#     for y in range(k):
#         b.append(0)
#     a.append(b)
#
# for i in range(k):
#     print(a[i])
#
# for x in range(k):
#     for y in range(k):
#         if x+y == k-1:
#             a[x][y] = 1
#         if x+y > k-1:
#             a[x][y] = 2
# for i in range(k):
#     print(*a[i])