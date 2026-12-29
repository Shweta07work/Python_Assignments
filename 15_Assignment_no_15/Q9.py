# 9. Write a lambda function using reduce() which accepts a list of numbers and returns the product of all elements.

from functools import reduce

Product = lambda A, B : A * B

def main():
    Data = list(map(int, input("Enter numbers (comma separated): ").split(",")))
    RData = reduce(Product, Data)
    print("Product of all elements:", RData)

if __name__ == "_main_":
    main()