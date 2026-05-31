
# remove duplicates from a sorted array
arr = [5,4,5,8,1,1,7,5,5,8,6,1,2,4,3,7]

arr= sorted(set(arr))
print(arr)

new_arr = []
for i in range(0, len(arr)):
    if arr[i] not in new_arr:
        new_arr.append(arr[i])
print(new_arr)


