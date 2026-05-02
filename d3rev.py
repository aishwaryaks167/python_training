n=int(input("enter : "))
total=0

while n>0:
    last=n%10
    total=total*10+last
    n=n//10
print(total)