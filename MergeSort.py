# Merge Two Sorted Arrays
def MergeArray(left_arr, right_arr):
    result = []
    i,j = 0,0
    while i<=len(left_arr)-1 and j<=len(right_arr)-1:
        if left_arr[i] <= right_arr[j]:
            result.append(left_arr[i])
            i +=1
        else:
            result.append(right_arr[j])
            j +=1
    while i<=len(left_arr)-1:
        result.append(left_arr[i])
        i +=1
    while j<=len(right_arr)-1:
        result.append(right_arr[j])
        j+=1

    return result

def MergeSort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr)//2
    left_arr = arr[:mid]
    right_arr = arr[mid:]
    left = MergeSort(left_arr)
    right = MergeSort(right_arr)
    return MergeArray(left,right)

nums = [3,1,6,2,4,8,7]
print(MergeSort(nums))


    
