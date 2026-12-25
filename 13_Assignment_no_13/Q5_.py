# 5. Write a program which accepts marks and displays grade.

marks = float(input("Enter the marks: "))

if marks >= 75:
   grade = 'A'
elif 65 <= marks < 75:
   grade = 'B'
elif 50 <= marks < 65:
   grade = 'C'
elif 35 <= marks < 50:
   grade = 'D'
else:
   grade = 'F'

print(f"The grade for marks {marks} is: {grade}")