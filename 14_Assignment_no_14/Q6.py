# 6. write a lambda function which accepts one number and returns true if number is even otherwise false.

No = int(input("Enter your number: "))

Odd = lambda No : True if No % 2 == 1 else False

Ans = Odd(No)

print(Ans)