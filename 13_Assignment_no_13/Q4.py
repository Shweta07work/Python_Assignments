# 4. Write a program which accepts one number and prints binary equivalent.

number = 10
binary = ''

while number > 0:
   binary = str(number % 2) + binary
   number //= 2
   
print(binary)

