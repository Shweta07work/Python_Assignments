# 5. Write a program which accepts one number and prints that many numbers in reverse order.

num = int(input("Enter your number: "))

def print_reverse(no):
   while no >= 1:
       print(no, end=" ")
       no -= 1
print_reverse(num)