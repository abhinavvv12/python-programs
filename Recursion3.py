# check if a string is palindrome

# # using loop
# name = "abhinav"
# lst = []
# for ch in name:
#     lst.append(ch)
# original_lst = lst[:]
# left = 0
# right = len(lst)-1
# while(left<=right):
#     lst[left], lst[right] = lst[right], lst[left]
#     left += 1
#     right -=1

# print((lst == original_lst))

# using Recursion

def checkPalindrome(name, left, right):
    if left<= right:
        return
    name_list = list(name)
    name_list[left], name_list[right] = name_list[right], name_list[left]
    checkPalindrome(name, left+1, right -1)

name = "abhinav"
Reversed_name = checkPalindrome(name, 0, len(name)-1)
print(Reversed_name)