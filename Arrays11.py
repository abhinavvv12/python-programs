# find the max sub Array
def maxSubArray( nums):
    n = len(nums)
    i = 0
    prev_sum = 0
    if n == 1:
        return nums[i]
    for i in range(1,n+1):
        subArray = nums[:i]
        prev_sum = max(prev_sum,sum(subArray))  
    print(prev_sum)
nums = [2,-5,6,-4,1,8,-1,9]
print(sum(nums))
maxSubArray(nums)

