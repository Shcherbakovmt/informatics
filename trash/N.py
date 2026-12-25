N = int(input())
minuts = 0
for i in range(1,N+1):
    if( i%2 == 1 ):
        minuts = minuts + 50
    if( i%2 == 0 ):
        minuts = minuts + 60

if (N%2 == 0):
    minuts = minuts - 15
if (N%2 == 1):
    minuts = minuts - 5
hours = 9 + minuts//60
minutes = minuts%60
print(hours, minutes)