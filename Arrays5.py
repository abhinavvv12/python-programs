# rotate an array by 1 place
nums = [5,6,8,7,4,2,1,9,3]
n = len(nums)
temp = nums[n-1]
for i in range(n-1):
    nums[i] = temp
    temp = nums[i+1]
    nums[i+1] = nums[i]
print(nums)
