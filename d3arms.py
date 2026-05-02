n=int(input("enter : "))
original=n
total=0

while n>0:
    last=n%10
    total=total+10+last**3
    n=n//10
if original==total:
    print("it is armstrong number")