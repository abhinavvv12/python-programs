# Two Sum Problem

nums = [1,2,3,4,5,0,2,3]
target = 5
result = []#[4,3,2,1,0,3,2]
for i in range(len(nums)):
    remaining = target-nums[i]
    if remaining in nums:
        result.append([i,nums.index(remaining)])
print(result)

# using recursion




