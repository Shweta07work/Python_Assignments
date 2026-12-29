# 3. write a lambda function which accepts two numbers and returns maximum number.

No1 = int(input("Enter Your 1st number: "))
No2 = int(input("Enter Your 2nd number: "))

Max = lambda A,B : A if A>B else B

Ans = Max(No1,No2)

print("Maximum number is: ", Ans)