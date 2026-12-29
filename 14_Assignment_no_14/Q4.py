# 4. write a lambda function which accepts two numbers and returns minimum number.

No1 = int(input("Enter Your 1st number: "))
No2 = int(input("Enter Your 2nd number: "))

Min = lambda A,B : A if A<B else B

Ans = Min(No1, No2)

print ("Minimum number is: ", Ans)