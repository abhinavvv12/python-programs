nums = [4,1,7,6,3,2,8]

def Partition(nums,low,high):
    p = nums[low]
    i,j = low,high
    



def quickSort(nums,low,high):
    if low<high:
        p = Partition(nums,low,high)
        quickSort(nums,low,p-1)
        quickSort(nums,p+1,high)

quickSort(nums,0,len(nums)-1)
print(nums)



    
               

