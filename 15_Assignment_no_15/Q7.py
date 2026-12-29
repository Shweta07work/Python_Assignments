# 7. Write a lambda function using filter() which accepts a list of strings and returns a list of strings having length greater than 5.

CheckLen = lambda s : len(s) > 5

def main():
    Data = input("Enter strings (comma separated): ").split(",")
    FData = list(filter(CheckLen, Data))
    print("Strings with length > 5:", FData)

if __name__ == "_main_":
    main()