# 1. Write a program which accepts one character and checks whether it is vowel or consonant.

Char = input("Enter your Character: ")

def ChkVowel(ch):
    if ch.lower() in ('a','e','i','o','u'):
        print("Vowel")
    else:
        print("Constant")
ChkVowel(Char)