nums = [[2,5,6],[5,4,8],[8,7,8]]
rows = len(nums)
cols = len(nums[0])

# print matrix
for i in range(0,rows):
    for j in range(0,rows):
        print(nums[j][i], end = " ")
    print()
print()
# print Upper triangle
for i in range(rows):
    for j in range(cols):
        if j>=i:
            print(nums[i][j], end = " ")
        else:
            print("*", end = " ")
    print()
print()
# print lower triangle
for i in range(rows):
    for j in range(cols):
        if i>=j:
            print(nums[i][j],end=" ")
        else:
            print("*",end=" ")
    print()
print()
# print diagonal elements
for i in range(rows):
    for j in range(cols):
        if i==j:
            print(nums[i][j],end=" ")
        else:
            print("*",end=" ")
    print()
print()

# Transpose of a matrix
result = [[0]*rows for _ in range(cols)]
for i in range(rows):
    for j in range(cols):
        result[j][i] = nums[i][j]
print(result)

