num = int(input("Enter a number :  "))
str1 = ""

while num > 0:
    rem = num % 2
    str1 = str(rem) + str1
    num = num // 2

print(str1)