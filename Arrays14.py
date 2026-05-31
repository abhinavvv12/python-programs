# longest consecutive sequence

nums = [100,4,200,1,3,2]
set1 = set(nums)
list1 = list(set1)
list1.sort()
print(list1)
max_length = 1
length = 1
if not nums:
    print(0)
for i in range(0, len(list1)-1):
    if list1[i]+1 == list1[i+1]:
        length+=1
        max_length = max(length,max_length)
    else:
        length = 1
print(max_length)

