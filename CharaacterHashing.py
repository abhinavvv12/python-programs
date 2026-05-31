# s = "azyxyyzaaaa"
# q = ["d", "a", "y", "z"]

# bruteforce approach
# for ch in q:
#     count = 0
#     for chr in s:
#         if ch == chr:
#             count +=1
#     print(count)

# using list
# hash_list = [0]*26
# for ch in s:
#     ascii_value = ord(ch)
#     index = ascii_value - 97
#     hash_list[index] +=1
# for ch in q:
#     ascii_value = ord(ch)
#     index = ascii_value - 97
#     print(ch, ":", hash_list[index])

# #using dictionary
# freq_dict = {}
# for ch in s:
#     freq_dict[ch] = freq_dict.get(ch,0)+1

# print(freq_dict)

#all characters included
s = "AzYxyYzAaaaDuIMOPFhag"
q = ["d", "a", "y", "z","A", "u", "M","O","@", "$", "!"]

# # using List
# hash_list = [0]*127
# for ch in s:
#     index = ord(ch)
#     hash_list[index] += 1
# for ch in q:
#     index = ord(ch)
#     print(ch, ":", hash_list[index])

# using dictionary
my_dict = {}
for ch in s:
    my_dict[ch] = my_dict.get(ch,0) +1

for ch in q:
    print(ch, ":", my_dict.get(ch,0))



