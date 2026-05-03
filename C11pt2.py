def swap1(a,b):
    a =a^b
    b = a^b
    a = a^b
    print("After swapping: a=", a,", b= ", b)
swap1(2,4)