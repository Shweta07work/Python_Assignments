num = int(input("Enter your number: "))

def Factorial(num):
    if (num == 1) or (num == 0):
        return 1
    return num * Factorial(num - 1)
print(Factorial(num))