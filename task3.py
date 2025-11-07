name=str(input("enter your name:"))
sub1=int(input("enter your sub1:"))
sub2=int(input("enter your sub2:"))
sub3=int(input("enter your sub3:"))
average=(sub1+sub2+sub3)/3
if average>=80 and average<=100:
    grade="A"
    comment="Excellent"
elif average>=70 and average<=79:
    grade="B"
    comment="Excellent"
elif average>=60 and average<=69:
    grade="C"
    comment="good"
elif average>=50 and average<=59:
    grade="D"
    comment="improve"
else:
    grade="fail"

print("name:",name)
print("average:",average)
print("grade:",grade,comment)


