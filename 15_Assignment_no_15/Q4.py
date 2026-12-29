# 4. Write a lambda function using reduce() which accepts a list of numbers and returns the addition of all elements.

from functools import reduce

Add = lambda A, B : A + B

def main():
    Data = list(map(int, input("Enter numbers (comma separated): ").split(",")))
    RData = reduce(Add, Data)
    print("Data after reduce:", RData)

if __name__ == "_main_":
    main()