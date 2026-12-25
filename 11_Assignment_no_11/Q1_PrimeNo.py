# 1. Write a program which accepts one number and checks whether it is prime or not.

num = int(input("Enter your number: "))

def ChkPrime(num):
     
    for i in range (2,num):
        if (num % i) == 0:
            print("The given number is not a prime number.")
            return
    else:
        print("The given number is prime number.")
ChkPrime(num)