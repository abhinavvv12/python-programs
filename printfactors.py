import math
result = []
num = 78
for i in range(1, int(math.sqrt(num)) + 1):
    if num % i == 0:
        result.append(i)
        if i != num // i:
            result.append(num // i)
result.sort()
print(result)# This code finds all the factors of the number 78 and prints them in sorted order.