# find the second largest element ion an array
import math
nums = [23,65,47,89,52,14,87,100,231]
def sec_largest(nums):
    largest = -math.inf
    sec_largest = -math.inf
    # for i in range(0, len(nums)):
    #     largest = max(largest, nums[i])
    # print(largest)

    # for i in range(0, len(nums)):
    #     if nums[i]>sec_largest and nums[i]!=largest:
    #         sec_largest = nums[i]
    # print(sec_largest)

    for i in range(0,len(nums)):
        if nums[i]>largest:
            sec_largest = largest
            largest = nums[i]
    print(largest)
    print(sec_largest)
    


sec_largest(nums)


