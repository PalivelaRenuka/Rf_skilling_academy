## 4. Develop a Python script that calculates and prints the result of raising a user-input base to a user-input exponent without using the ** operator.

base = int(input("Enter the base number: "))
exponent = int(input("Enter the exponent: "))
result = 1
for i in range(exponent):
    result = result * base
print("\nThe result is:", result)