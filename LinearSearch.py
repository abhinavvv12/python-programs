def linear_search(arr,x):
    for i in range(len(arr)):
            if arr[i] == x:
                return i
    return -1
nums = [4,3,2,6,5,8,9]
print(linear_search(nums,5))