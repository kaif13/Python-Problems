
num = int(input("Enter the number: "))
power = int(input("Enter power: "))
temp = num
for i in range(1,power):
    num = num * temp
print(num)    
