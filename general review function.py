def hi():
    print("Hello World!")
def add(a,b):
    print(a+b)

def ikiussu(b):
    if b==0:
        return 1
    else:
        return(2*ikiussu(b-1))
