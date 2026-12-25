n = 0
for elem1 in "ABX":
    for elem2 in "ABX":
        for elem3 in "ABX":
            for elem4 in "ABX":
                for elem5 in "ABX":
                    for elem6 in "ABX":
                        s = elem1 + elem2 + elem3 + elem4 + elem5 + elem6
                        if s.count("X") == 1:
                            n += 1
print(n)