# 10.Write a lambda function using filter() which accepts a list of numbers and returns the count of even numbers.

CheckEven = lambda No : No % 2 == 0

def main():
    Data = list(map(int, input("Enter numbers (comma separated): ").split(",")))
    FData = list(filter(CheckEven, Data))
    print("Count of even numbers:", len(FData))

if __name__ == "_main_":
    main()