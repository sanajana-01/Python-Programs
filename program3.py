
iNo = 0
def Divisible(ino):
    if (ino % 5 == 0):
        return True
    else:
        return False
    
print("enter the value")
iNo = int(input())

bRet = Divisible(iNo)
if(bRet):
    print("Divisible by 5")
else:
    print("Not Divisible by 5")

