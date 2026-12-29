# 1. Write a lambda function using map() which accepts a list of numbers and returns a list of squares of each number.

square = lambda No : No * No

def main():
    Data = list(map(int, input("Enter your list (comma separated): ").split(",")))
    
    MData = list(map(square, Data))
    print("Data after map:", MData)

if __name__ == "_main_":
    main()