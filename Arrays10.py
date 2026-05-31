# two sum problem
# Bruteforce solution
def twoSum(nums, target):
        n = len(nums)
        result = []
        for i in range(n):
            for j in range(n):
                if i!=j:
                    if nums[i]+nums[j]  == target:
                        result.append(i)
                        result.append(j)
                        return result
nums = [1,2,3,4,5,6,7,8,9]
target = 9
print((twoSum(nums,target)))

# optimal solution
for i in range(len(nums)):
     num1 = nums[i]
     