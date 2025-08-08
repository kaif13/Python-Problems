num = int(input("Enter Number "))
num_len = len(str(num));
sum_p = 0
temp = num
while temp>0:
    digit = temp%10;
    sum_p+=digit**num_len
    temp = temp//10;
if sum_p == num:
    print("Armstrong Number")
else:    
   print("Not an armstrong number")