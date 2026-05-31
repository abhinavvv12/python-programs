#  selection sort

lst = [6,5,2,8,9,4,1,3]
for i in range(0, len(lst)-1):
    min_index = i
    for j in range(i+1, len(lst)):
        if lst[min_index] > lst[j]:
            min_index = j
    lst[i], lst[min_index] = lst[min_index], lst[i]
print(lst)