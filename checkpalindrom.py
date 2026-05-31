num = 121
OriginalNum = num

def checkPalindrome(numToReverse):
    result = 0
    while numToReverse > 0:
        ld = numToReverse%10
        result = (result*10) + ld
        numToReverse = numToReverse//10
    return result == OriginalNum
ReverseNum = checkPalindrome(num)
print(ReverseNum)

