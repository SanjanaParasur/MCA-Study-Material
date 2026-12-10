n = int(input("Enter the Number"))
pos = int(input("Enter the position"))
bit=int(input("Enter Bit"))

if (bit == 1):
    n = n(1 << pos)
    print(n)
elif (bit == 0):
    n = n & (n(1 << pos))
    print(n)
else:
    print("Invalid Bit")
