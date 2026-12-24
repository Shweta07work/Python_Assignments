num = int(input("Enter your number: "))
def table(num):
    for i in range(1, 11):
        print(num, "X", i ,"=", num*i)
table(num)
