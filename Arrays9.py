# find the missing number in an array
arr = [2,4,9,3,5,7,7,8,0]
arr.sort()
for i in range(len(arr)):
    if arr[i] != i:
        print(i)
        break

