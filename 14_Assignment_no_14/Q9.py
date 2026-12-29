# 9. write a lambda function which accepts two number and returns multiplication.

No1 = int(input("Enter your 1st number: "))
No2 = int(input("Enter your 2nd number: "))

Multiply = lambda No1,No2 : No1 * No2

Ans = Multiply(No1, No2)

print(f"Multiplication is: {Ans}")