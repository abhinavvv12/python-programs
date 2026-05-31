# bubble sort

lst = [6,5,2,8,9,4,1,3]
n = len(lst) 
for i in range(n-2,0,-1):
    for j in range(0,i+1):
        if lst[j]>lst[j+1]:
            lst[j], lst[j+1] = lst[j+1], lst[j]
print(lst)

