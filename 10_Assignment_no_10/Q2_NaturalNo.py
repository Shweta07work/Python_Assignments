num = int(input("Enter your number: "))

def natural(num):
    if (num == 1):
        return 1
    return num + natural(num-1)
print(natural(num))