# 8. Write a lambda function using filter() which accepts a list of numbers and returns a list of numbers divisible by both 3 and 5.

Div3And5 = lambda No : (No % 3 == 0 and No % 5 == 0)

def main():
    Data = list(map(int, input("Enter numbers (comma separated): ").split(",")))
    FData = list(filter(Div3And5, Data))
    print("Divisible by 3 and 5:", FData)

if __name__ == "_main_":
    main()