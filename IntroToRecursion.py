# #Head recursion
# def Greet(count):
#     if count == 4:
#         return
#     print("Hello World")
#     Greet(count+1)
# count = 0
# Greet(count)


# Tail Recursion(also called as backTracking)
def PrintName(count):
    if(count == 5):
        return
    
    PrintName(count+1)
    print("Abhinav")
count = 0
PrintName(count)