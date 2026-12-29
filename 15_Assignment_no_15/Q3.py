# 3. Write a lambda function using filter() which accepts a list of numbers and returns a list of odd numbers.

CheckOdd = lambda No : No % 2 != 0

def main():
    Data = list(map(int, input("Enter numbers (comma separated): ").split(",")))
    FData = list(filter(CheckOdd, Data))
    print("Data after filter:", FData)

if __name__ == "_main_":
    main()