def printEven(iNo):
    for iCnt in range (1,iNo * 2 + 1):
        if (iCnt % 2 ==0):
            print(iCnt)

iNo = int(input("Enter the number : "))
printEven(iNo)