nums = [4,6,9,8,2,5,7,1]
for i in range ( 1, len(nums)):
    key = nums[i] #current element to insert in the sorted part
    j = i-1
    while j>=0 and nums[j] > key:
        nums[j+1] = nums[j]
        j = j - 1
    nums[j+1] = key #to insert key in the correct place    

print(nums)



