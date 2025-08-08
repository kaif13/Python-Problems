


str = input("Enter Words ").lower();
str=str.lower()
flag = 0;
for char in str:
    if char in "aeiou":
       flag+=1;
print(flag);