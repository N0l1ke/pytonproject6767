def matreshka(n):
    if n ==1:
        print("Матрёшка")
    else:
        print("верх матрёшки",n)
        matreshka(n-1)
        print("низ матрёшки",n)
matreshka(5)