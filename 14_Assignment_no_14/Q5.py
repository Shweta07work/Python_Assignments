# 5. write a lambda function which accepts one number and returns true if number is even otherwise false.

No = int(input("Enter your number: "))

Even = lambda No : True if No % 2 == 0 else False

Ans = Even(No)

print(Ans)