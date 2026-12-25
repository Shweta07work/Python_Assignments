# 3. Write a program which accepts one number and prints sum of digits.

num = int(input("Enter your number: "))

def SumDigit(num):
    sum = 0
    for i in range(len(str(num))):
        sum = sum + (num % 10)
        num = num // 10
    print(sum)
SumDigit(num)