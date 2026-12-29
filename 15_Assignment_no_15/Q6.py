# 6. Write a lambda function using reduce() which accepts a list of numbers and returns the minimum element.

from functools import reduce

MinNum = lambda A, B : A if A < B else B

def main():
    Data = list(map(int, input("Enter numbers (comma separated): ").split(",")))
    RData = reduce(MinNum, Data)
    print("Minimum number:", RData)

if __name__ == "_main_":
    main()