## merge two sorted lists
# def Merge_lists(num1, num2):
#     result = []
#     i,j = 0,0
#     n = len(num1)
#     m = len(num2)
#     while i<n and j<m:
#         if num1[i] < num2[j]:
#             if num1[i] not in result:
#                 result.append(num1[i])
#             i +=1  
#         else:
#             if num2[j] not in result:
#                 result.append(num2[j])
#             j+=1
#     while i<n:
#         if num1[i] not in result:
#             result.append(num1[i])
#         i+=1
#     while j<m:
#         if num2[j] not in result:
#             result.append(num2[j])
#         j+=1
#     return result
num1 = [2,3,4,5,5,6,7,8,9]
num2 = [2,4,5,6,6,8,8,9]
# result = Merge_lists(num1,num2)
# print(result)

answer = list(set(num1+num2)) 
print(answer)