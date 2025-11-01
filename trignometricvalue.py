import math

degree=float(input("Enter angle in terms of degrees: "))

radian=math.radians(degree) #python uses radians by default

print(f"The sine value for {degree} is: {math.sin(radian)}")
print(f"The cosine value for {degree} is: {math.cos(radian)}")
print(f"The tangent value for {degree} is: {math.tan(radian)}")




