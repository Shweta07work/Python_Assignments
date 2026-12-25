# 2. Write a program which accepts one number and prints its factors.

num = int(input("Enter Your number: "))

def Factors(n):
    print(f"Factors of {n} are: ", end="")
    for i in range(1, n + 1):
        if n % i == 0:  
            print(i, end=" ")  
    print()  
Factors(num)