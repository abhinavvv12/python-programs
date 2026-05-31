# rotate an array by k places
nums = [5,6,8,7,4,2,1,9,3]
def RotateArray(nums,k):
    if k == 0:
        return nums
    n = len(nums)
    temp = nums[n-1]
    for i in range(n-2,-1,-1):
        nums[i+1] = nums[i]
    nums[0] = temp
    RotateArray(nums,k-1)
RotateArray(nums,3)
print(nums)

