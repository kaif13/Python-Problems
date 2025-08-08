

num = int(input("Enter the number: "))
Flag = 0;
if num<1:
    print("Not a Prime Number")
else:
    for i in range(2, num+1):
        if num%i == 0:
            Flag+=1;
        break;
if Flag==0 or num==2:
    print("Prime Number")
else:
    print("Not a Prime Number")        