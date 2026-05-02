n=int(input("enter :"))
first=0
second=1
while first<=n:
    print(first)
    third=first+second
    first,second=second,third
    