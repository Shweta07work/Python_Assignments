# 3. Write a program which accepts one number and checks whether it is perfect number or not.

def is_perfect(n):
   return n == sum(i for i in range(1, n) if n % i == 0)

for number in [6, 28, 12, 496]:
   print(f"{number} -> {'Perfect' if is_perfect(number) else 'Not Perfect'}")