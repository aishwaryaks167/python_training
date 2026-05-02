num = int(input("Enter a number : "))
rev=0
while num>0: 
        digit = temp%10
        sum+=digit**3
        temp//=10
        if sum==num:
            print("armstrong number ")
        else:
            print("not armstrong")
else:
        print("please enter a valid 3 digit number")