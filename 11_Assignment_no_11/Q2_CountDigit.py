# 2.Write a program which accepts one number and prints count of digits in that number.

num = int(input("Enter your number: "))

def Count(num):
    print(len(str(num)))
Count(num)