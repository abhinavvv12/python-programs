num = 153
n = num
nod = len(str(num)) #number of digits
total = 0
while num>0:
    ld = num%10
    total = total+(ld**nod)
    num = num//10
print((total == n))
    