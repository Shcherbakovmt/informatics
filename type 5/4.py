def R(N):
    N_2 = bin(N)[2:]
    if N_2.count('1') % 2 == 0:
        N_2 = N_2 + "0"
        new_str = "10" + N_2[2:]
    else:
        N_2 = N_2 + "1"
        new_str = "11" + N_2[2:]
    return int(new_str, 2)

m = 0
for N in range(1, 10000):
    result = R(N)
    if result < 35:
        m = N
print(m)