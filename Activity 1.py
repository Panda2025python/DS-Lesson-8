def numberofbits(n):
    ones = 0
    zeros = 0
    temp = n
    while (n):
        if (n & 1 == 1):
            ones += 1
        else:
            zeros += 1
        n >>=1

    print("Ones = ", ones,"Zeros", zeros)

number = int(input("Enter your number"))
numberofbits(number)