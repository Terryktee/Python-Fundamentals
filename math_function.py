import math

x = 9

print(math.pi)
print(math.e)

result =  math.sqrt(x)
print(result)

print(math.floor(x))

#Calculate Circumeference
radius = float(input('Enter the radius of a circle: '))
circumference = 2 * math.pi * radius

print(f"The circumference is : {round(circumference,2)}")


#Calculate Area of circle

radius = float(input("Enter the radius of a circle: "))

area = math.pi * pow(radius,2)

print(f"The area of the circle is {round(area,2)} cm^2")

#Hypotese

a = float(input("Enter side A: "))
b = float(input("Enter side B: "))
c = math.sqrt(pow(a,2) + pow(b,2))

print(f"Side C = {c}")
