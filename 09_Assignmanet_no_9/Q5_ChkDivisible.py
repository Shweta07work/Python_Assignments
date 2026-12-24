num = int(input("Enter your number: "))

def ChkDivisible(num):
    if num % 3 == 0 and num % 5 == 0:
        print("Divisible by 3 and 5")
    else:
        print("Cannot Divisible by both")
ChkDivisible(num)