"""
2149. Rearrange Array Elements by Sign
You are given a 0-indexed integer array nums of even length consisting of an equal number of positive and negative integers.

You should return the array of nums such that the array follows the given conditions:

Every consecutive pair of integers have opposite signs.
For all integers with the same sign, the order in which they were present in nums is preserved.
The rearranged array begins with a positive integer.
Return the modified array after rearranging the elements to satisfy the aforementioned conditions."""

nums = [3,1,-2,-5,2,-4]
new_list = [0]*len(nums)
pos_index = 0
neg_index = 1
for num in nums:
    if num>0:
        new_list[pos_index] = num
        pos_index +=2
    else:
        new_list[neg_index] = num
        neg_index +=2
print(new_list)