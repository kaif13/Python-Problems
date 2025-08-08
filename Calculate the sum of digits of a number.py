num = int(input("Enter Number: "))
sum1 = 0
while num>0:
    temp = num%10;
    sum1 = sum1+temp;
    num = num//10;
print(sum1)