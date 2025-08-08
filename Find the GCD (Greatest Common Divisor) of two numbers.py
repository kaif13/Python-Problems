
num1 = int(input("Enter the number 1: "))
num2 = int(input("Enter the number 2: ")) 
temp = 0     
for i in range(1,max(num1,num2)):
    if num1%i==0 and num2%i==0:
        temp = i;
print(temp)        