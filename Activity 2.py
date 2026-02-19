def setornot(number, n):
    if number & (1 << (n - 1)):
        print("This is a set")
    else:
        print("This is not a set")
number = int(input("Enter your number"))
n = int(input("Enter your bit number"))
setornot(number, n)
