student_name=str(input("Enter student name"))
Admission_number=int(input("Enter adamission number"))
Meal_type=str(input("Enter meal type(Break fast,Lunch,Supper)"))
Payment_amount=int(input("Enter payment amount(100,200,250)"))
remaining_balance=1000-Payment_amount
if remaining_balance>=150:
 transaction="Approved"
 advice="keep up the top up schedule"
elif remaining_balance<150:
 transaction="Rejected"
 advice="improve the weekly top up schedule"
print("student name:",student_name)
print("admission number:",Admission_number)
print("meal type:",Meal_type)
print("payment amount:",Payment_amount)
print("transaction:",transaction)
print(" remaining balance:",remaining_balance)
print("advice",advice)