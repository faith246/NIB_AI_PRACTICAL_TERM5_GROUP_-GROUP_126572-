food=int(input("Enter food expenses \n"))
transport=int(input("Enter transport expenses \n"))
utilities=int(input("Enter utility expenses \n"))
total=food+transport+utilities
percentage_food=(food/total)*100
if percentage_food >50:
    print("You are overspending on food")
else:
    print("You are okay")
percentage_utilities=(utilities/total)*100
if percentage_utilities <20:
    print("Utilities spending is minimal")
else:
    print("Utilities spending is maximum")
print("Food expenses are: \t",food)
print("Transport expenses are: \t",transport)
print("Utilities expenses are: \t",utilities)
print("Total expenses are: \t",total)
print("Percentage utilities are: \t",percentage_utilities)
print("Percentage food are: \t",percentage_food)