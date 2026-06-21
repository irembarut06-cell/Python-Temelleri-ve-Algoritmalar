def exponential (a,b):
    if b==0:
        return 1
    else:
        return a*exponential(a,b-1)
a=int(input("Enter the base"))
b=int(input("Enter the top"))
print(exponential(2,4))
