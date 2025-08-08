


num = int(input("Enter the number"))
a = 0
b = 1
for i in range(0, num):
    print(a,end=" ");
    temp = a
    a = b
    b = temp +b
    