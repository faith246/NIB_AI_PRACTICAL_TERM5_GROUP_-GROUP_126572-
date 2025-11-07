import cmath
a=int(input("enter a"))
b=int(input("enter b"))
c=int(input("enter c"))
X1=(-b + cmath.sqrt(b**2 - 4*a*c))/(2*a)
X2=(-b - cmath.sqrt(b**2 - 4*a*c))/(2*a)
if X2 >=1:
    print("real")
elif X1 >= 1:
    print("real")
else:
    print("distinct")


print("Root 1:",X1)
print("Root 2:",X2)
