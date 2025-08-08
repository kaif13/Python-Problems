    

n = int(input("Enter the number: "))
for num in range(2, n+1):
    for k in range(2, num):
        if num % k == 0:
            break
    else:
        print(num)
