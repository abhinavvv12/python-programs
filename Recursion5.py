#  find the fibonacci of a number
def printfibonacci(n, first, second):
    if n-2 == 0:
        return
    first, second = second, first+second
    print(second)
    printfibonacci(n-1,first, second)
print(0)
print(1)
printfibonacci(10,0,1)

