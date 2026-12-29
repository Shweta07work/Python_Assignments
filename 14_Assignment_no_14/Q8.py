# 8. write a lambda function which accepts two number and returns addition.

No1 = int(input("Enter your 1st number: "))
No2 = int(input("Enter your 2nd number: "))

Add = lambda No1,No2 : No1 + No2

Ans = Add(No1, No2)

print(f"Addition is: {Ans}")