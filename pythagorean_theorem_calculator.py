#PYTHAGOREAN THEOREM CALCULATOR
#Calculates the hypotenuse of a right triangle
#Formula: c = √(a² + b²)

print("Welcome to the Pythagorean Theorem Calculator!")
print("-" * 50)
print("This program calculates the hypotenuse (c) of a right triangle")
print("given the lengths of the other two sides (a and b).")
print("-" * 50)
try:
    a = int(input('a = '))
    b = int(input("b = "))
    c = (a**2 + b**2)**0.5
    print("c = " , c)
except:
    print("Please enter a valid integer.")