# num = 7896
# result = []
# while num/10 != 0:
#     result.append(num%10)
#     num = num//10

# print(result)

# optimal solution
# returns the count of digits
import math
num = 98665411
digits = int(math.log(num,10)+1)
print(digits)




