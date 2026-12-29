# 5. Write a lambda function using reduce() which accepts a list of numbers and returns the maximum element.

from functools import reduce

MaxNum = lambda A, B : A if A > B else B

def main():
    Data = list(map(int, input("Enter numbers (comma separated): ").split(",")))
    RData = reduce(MaxNum, Data)
    print("Maximum number:", RData)

if __name__ == "_main_":
    main()