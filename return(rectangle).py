def area(l,w):
    A=l*w
    return A
def perimeter(l,w):
    P=2*(l+w)
    return P
l=int(input("Enter the length of the rectangle's long side."))
w=int(input("Enter the shorter side of the rectangle."))
print("Rectangle's area=",area(l,w),"m^2")
print("Rectangle's perimeter=",perimeter(l,w),"m")
