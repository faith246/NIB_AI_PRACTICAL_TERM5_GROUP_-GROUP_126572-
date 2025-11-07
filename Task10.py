name=str(input("Enter your Name \n"))
Subject = str(input("Enter your preferred Subject (Maths , science, Art, Business, Home Science)\n"))
if Subject == "Maths":
    print(" -Data Analyst \n -Engineer\n")
elif Subject== "Science":
    print(" -Lab Technician \n -Researcher \n")
elif Subject == "Art":
    print(" -Designer \n -Animator \n")
elif Subject == "Business":
    print(" -Marketer \n -Accountant \n")
elif Subject == "Home Science":
    print(" -Catering \n -Accommodation \n")
else:
    print("Invalid ")