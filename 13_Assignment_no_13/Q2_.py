# 2. Write a program which accepts radius of circle and prints area of circle.

import math

radius = int(input("Enter the radius of the circle: "))
print(f"Radius of the circle: {radius}")

area = math.pi * radius ** 2
circumference = 2 * math.pi * radius

print(f"Area of the circle: {area}")
print(f"Circumference of the circle: {circumference}")