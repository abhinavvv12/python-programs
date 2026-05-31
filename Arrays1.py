# find the largest element in an array
arr= [62,56,87,96,85,45,12,63,55,54]
largest = arr[0]
for i in range (1, len(arr)-1):
    if arr[i] > largest:
        largest = arr[i]
    # largest = max(largest,arr[i])
print(largest)

# largest = float("-inf")
# print(largest)n


