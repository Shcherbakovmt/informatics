n = int(input())
m = int(input()) # n > m


print( (n%m + 1) * (n>m) + (m>n) * (m%n + 1) + (m==n) * 1)