# 7. write a lambda function which accpets one number & returns True, if number is divisible by 5; otherwise False.

No = int(input("Enter your number: "))

Div = lambda No : True if No % 5 == 0 else False

Ans = Div(No)

print(Ans)