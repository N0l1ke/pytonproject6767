def chisla(n):
    if n <= 0:
        return
    print(n)
    chisla(n-1)
    print(n)
chisla(5)