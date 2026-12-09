def Display(ino):
    for i in range (ino * -1, ino + 1):
        print(i, end = "\t")

iNo = int(input("Enter the number :\n"))
Display(iNo)