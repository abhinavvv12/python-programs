nums = [1,3,5,6]
target = 5
new_nums = nums.sort()
lower = 0
higher = len(nums)
for i in range(len(nums)):
    mid = (lower+higher)//2
    if target == new_nums[mid]:
        print(mid)
    elif target <= new_nums[mid]:
        lower =0
        higher = mid
    else:
        lower = mid
        higher = len(nums)