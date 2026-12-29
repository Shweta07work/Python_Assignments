# 8. write a lambda function which accepts Three numbers and returns largest number.

# lambda is used for one line code, and it is a little lengthy code so we use def.

No1 = int(input("Enter 1st number: "))
No2 = int(input("Enter 2nd number: "))
No3 = int(input("Enter 3rd number: "))

def largest(No1,No2,No3):

    if (No1>No2) and (No1>No3):
        print(f"The largest number is {No1}")

    elif (No2>No1) and (No2>No3):
        print(f"The largest number is {No2}")

    else:
        print(f"The largest number is {No3}")

largest(No1, No2, No3)