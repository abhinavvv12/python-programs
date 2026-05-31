nums = [2,3,4,5,6,7,8,9]
low = 0
high = len(nums)-1
target = 5
# for i in range(len(nums)):
#     mid = (low+high)//2
#     if nums[mid] == target:
#         print(mid)
#         break
#     elif nums[mid] >= target:
#         high = mid-1
#         low = 0
#     else:
#         low = mid+1
#         high = len(nums)-1
# print(-1)

# using Recursion
def Binarysearch(nums,low,high,target):
    if low>high:
        return -1
    mid = low+(high-low)//2
    if nums[mid] == target:
        return 
    elif target>nums[mid]:
        return Binarysearch(nums,mid+1,high,target)
    else:
        return Binarysearch(nums,low,mid-1,target)
result = (Binarysearch(nums,low,high,target))
print(result)
    