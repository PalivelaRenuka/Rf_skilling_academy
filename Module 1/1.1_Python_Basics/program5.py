## 5. Write a program that takes coefficients of a quadratic equation
##as input and solves for the roots. Handle both real and complex roots.

a = float(input("Enter coefficient a: "))
b = float(input("Enter coefficient b: "))
c = float(input("Enter coefficient c: "))

d = (b * b) - (4 * a * c)

if d == 0:
    root = -b / (2 * a)
    print("Roots are real and equal")
    print("Root 1 =", root)
    print("Root 2 =", root)


elif d > 0:
        root1 = (-b + d ** 0.5) / (2 * a)
        root2 = (-b - d ** 0.5) / (2 * a)
        print("Roots are real and different")
        print("Root 1 =", root1)
        print("Root 2 =", root2)

else:
    real = -b / (2 * a)
    imag = ((-d) ** 0.5) / (2 * a)

    print("Roots are complex")
    print("Root 1 =", real, "+", imag, "i")
    print("Root 2 =", real, "-", imag, "i")