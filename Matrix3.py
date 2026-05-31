# rotate matrix by 90degrees
nums = [[2,5,6],[5,4,8],[8,7,8]]
m = len(nums)
n = len(nums[0])
for j in range(0,n):
    for i in range(m-1,-1,-1):
        print(nums[i][j], end=" ")
    print()
print()