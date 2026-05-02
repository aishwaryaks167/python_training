a=float(input("enter side 1 : "))
b=float(input("enter side 2 : "))
c=float(input("enter side 3 : "))
#check validity
if a+b>c and b+c>a and a+c>b:
    if a==b and b==c:
        print("equilateral triangle")
    elif a==b or b==c or a==c:
        print("isosceles triangle")
    else:
        print("scalene triangle")
else:
    print("not a triangle")