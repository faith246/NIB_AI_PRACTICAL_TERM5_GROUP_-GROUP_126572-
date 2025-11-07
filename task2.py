#trapezium area
import math
a=int(input("enter a:"))
b=int(input("enter b:"))
h=int(input("enter h:"))
radius=int(input("enter radius"))
areaoftrapezium=0.5*(a+b)*h
areaofcircle=math.pi*radius**2
shaded=areaoftrapezium-areaofcircle
print("area of trapezium",areaoftrapezium)
print("area of circle",areaofcircle)
print("area of shaded region",shaded)