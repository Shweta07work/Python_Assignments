from sys import getsizeof

x = input("Enter any data: ")

print("Data Type: ", type(x))
print("Memory Address: ", id(x))
print("Size in Bytes: ", getsizeof(x))