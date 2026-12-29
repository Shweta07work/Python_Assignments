# write a lambda function which accepts one number and returns cube of that number.

No = int(input("Enter your number: "))

Cube = lambda No : No**3

Ans = (Cube(No))

print("Cube number is: ", Ans)