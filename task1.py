#salary calculator
name=input("enter name: ")
gender=input("enter gender:")
payrollnumber=int(input("enter payrollnumber:"))
jobgroup=str(input("enter jobgroup :"))
salary=int(input("enter salary:"))

#logics
if jobgroup =="J":
    Allowance=5000
elif jobgroup=="K":
    Allowance=5500
elif jobgroup=="L":
    Allowance=6000
elif jobgroup=="M":
    Allowance=6500
else:
    Allowance=0
print("invalid digit")
grosspay=salary+Allowance
taxes=0.12*salary
netpay =grosspay-taxes
print("name:",name)
print("gender:",gender)
print("jobgroup:",jobgroup)
print("payrollnumber:",payrollnumber)
print("salary:",salary)
print("grosspay:",grosspay)
print("taxes:",taxes)
print("netpay:",netpay)



