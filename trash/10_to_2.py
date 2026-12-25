n = int(input())
s = ""
while n > 0:
    s = s + str( n%2 )
    n = n // 2
s = s[::-1]
print(s)
