def find_median(arr,n):
    if n%2==0:
        mid = n//2-1
        mid1 = arr[mid]
        mid2 = arr[mid+1]
        median = (mid1+mid2)//2
        return median
    else:
        mid = n//2 
        median = arr[mid]
        return median 
def Count_operations(nums):
    arr = sorted(nums)
    n = len(nums)
    median = find_median(arr,n)
    total_operations = 0
    for i in range(n):
        operations = 0
        if arr[i]>median:
            while arr[i]!= median:
                arr[i]-=1
                operations+=1
        if arr[i]<median:
            while arr[i]!= median:
                arr[i]+=1
                operations+=1
        total_operations += operations
    return total_operations
nums = [1,2,9,10]
n = len(nums)
print((Count_operations(nums)))

                
            

        