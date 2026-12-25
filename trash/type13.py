def f(n, array):
    if n == 6:
        if 11 in array:
            print(array)
            return 1
        else:
            return 0
    if n < 6:
        return 0
    new_array = array.copy()
    new_array.append(n)
    return f(n-1, new_array) + f(n-2, new_array) + f(n//3, new_array)

print(f(16, []))