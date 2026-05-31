# print factorial
def printfactorial(n):
    if n==1:
        return 1
    return n*printfactorial(n-1)
x = printfactorial(5)
print(x)