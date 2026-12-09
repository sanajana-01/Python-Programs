def DisplayChar(ch):
    if ch >= 'a' and ch <= 'z':
        ch = (chr(ord(ch) - 32))
        print(ch)
    else:
        ch = (chr(ord(ch) + 32))
        print(ch)

ch = '\0'
print("Enter the charater :")
ch = input()

# print("Enter the string :")
# ch1 = input()

# print("Enter the float :")
# ch2 = float(input())

# print("Enter the double :")
# ch3 = float(input())

# print("Enter the boolean :")
# ch3 = bool(input())

DisplayChar(ch)