# loan eligibility user input
name=str(input("Enter name \n"))
age=int(input("Enter age \n"))
monthly_income=int(input("Enter monthly income \n"))
credits_score=int(input("Enter credits score \n"))
if monthly_income >=30000 and credits_score >= 700:
   print("Approved ")
elif monthly_income >= 30000 and credits_score < 700:
   print("Rejected  - Credit Score below expectations")
elif monthly_income < 30000 and credits_score >= 700:
   print("Rejected - Monthly income below the requirements")
elif monthly_income < 30000 and credits_score < 700:
   print("Rejected - You have not reached the requirements")