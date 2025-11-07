# traffic fine user input
vehicle_number=int(input("Enter vehicle number"))
speed=int(input("Enter speed"))
if speed <=80 :
    fine=0
    advice="perfect"
elif speed>=81 and speed<=100:
    fine=3000
    advice="adjust your speed"
elif speed >=101 and speed<=120:
    fine=7000
    advice="Slow down"
else :
    fine=15000
    advice="slow down"
print("speed",speed)
print("fine",fine)
print("advice",advice)