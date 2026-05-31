# print the frequency of elements present in m from n
# for eg: 5(from m) comes 3times(in n) 

n = [5,3,2,2,1,5,5,7,5,10]
m = [10,111,1,9,6,7,2,5]

# bruteforce approach
# list = []
# for num in m:
#     count = 0
#     for number in n:
#         if num == number:
#             count+=1
#     list.append(count)
# print(list)

# using list

# hash_list = [0]*11
# for num in n:
#     hash_list[num]+=1

# for num in m:
#     if num<1 or num>10:
#         print(0)
#     else:
#         print(hash_list[num])

# using dictionary

# my_dict = {}
# for num in n:
#     if num in my_dict:
#         my_dict[num] +=1
#     else:
#         my_dict[num] = 1

# print(my_dict[])




# simpilified dict

freq = {}
for num in n:
    freq[num] = freq.get(num,0)+1

print(freq)


