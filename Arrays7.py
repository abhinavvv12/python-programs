# move zeroes to the end of the list
nums = [1,0,2,4,3,0,0,3,5,1]
n = len(nums)
pos = 0
for i in range(0, n):
    if nums[i] != 0:
        nums[i], nums[pos] = nums[pos], nums[i]
        pos+=1
print(nums)
