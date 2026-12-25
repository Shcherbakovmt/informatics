
def ten_to_three(a):
    ans = ""
    while a > 0:
        ans = str(a%3) + ans
        a = a//3
    return ans

def summ(N_three):
    ans_sum = 0
    for i in N_three:
        ans_sum += int(i)
    return ans_sum

# print(ten_to_three(N))
def algoritm(N_three):
    N_three = ten_to_three(N)

    if N%3 == 0:
        N_three = N_three + N_three[-2:]
    else:
        N_three = N_three + ten_to_three(summ(N_three) * 3)

    R = N_three
    R_10 = int(R, 3)
    return R_10

ans = 0
minn = 10000000

for N in range(1, 2000):
    number = algoritm(N)
    if abs(number - 910) < minn:
        minn = abs(number - 910)
        ans = number

print(ans, minn)