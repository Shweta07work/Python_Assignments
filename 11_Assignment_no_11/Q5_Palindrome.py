# 5. Write a program which accepts one number and checks whether it is palindrome or not.

num = int(input("Enter your number: "))
def Palindrome(No):
    s = str(num)
    if s == s[ : :-1]:
        print("Palindrome")
    else:
        print("Not Palindrome")
Palindrome(num)