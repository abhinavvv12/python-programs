# Reverse an array
lst = [2,5,4,7,8,9,1,3]
def ReverseList(lst, first, last):
    if first >= last:
        return
    temp = lst[first]
    lst[first] = lst[last]
    lst[last] = temp
    ReverseList(lst,first+1, last-1)

ReverseList(lst, 0, len(lst)-1)
print(lst)

# # using while loop
# lst1 = [2,5,4,7,8,9,1,3]
# left, right = 0, len(lst1)-1
# while(left<=right):
#     lst1[left], lst1[right] = lst1[right], lst1[left]
#     left +=1
#     right -=1
# print(lst1)


