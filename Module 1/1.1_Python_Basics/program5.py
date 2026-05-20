## 5  Write a program that takes coefficients of a quadratic equation as input and
# solves for the roots. Handle both real and complex roots.


import cmath  
a = float(input("Enter coefficient a: "))
b = float(input("Enter coefficient b: "))
c = float(input("Enter coefficient c: "))
d = (b * b) - (4 * a * c)
root1 = (-b + cmath.sqrt(d)) / (2 * a)
root2 = (-b - cmath.sqrt(d)) / (2 * a)
print("\nThe roots are:")
print("Root 1 =", root1)
print("Root 2 =", root2)