def simple_list(n: int):
    lst = [True] * n
    lst[0] = lst[1] = False
    for k in range(2, n):
        if lst[k]:
            for m in range (2 * k, n, k):
                lst[m] = False
    return lst
lst = simple_list(20)
for k in range(20):
    print(k, "-", "прстое" if lst[k] else "состовное")
