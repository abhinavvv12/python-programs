# nums = [2,5,6,8,7,4,5,2,1,9,6,3,3,5,4,8,4,5,9,6,1,2,2,2]
# freq_map = {}
# for i in range(0, len(nums)):
#     if nums[i] in freq_map:
#         freq_map[nums[i]] +=1
#     else:
#         freq_map[nums[i]] = 1
# print(freq_map[5])

nums = [2,5,6,8,7,4,5,2,1,9,6,3,3,5,4,8,4,5,9,6,1,2,2,2]
freq_map = {}
for i in range(0, len(nums)):
    freq_map[nums[i]] = freq_map.get(nums[i], 0) + 1

print(freq_map[2])