import getpass

username = input("Enter your username: ")
password = getpass.getpass("Enter your password: ")
if username == "admin" and password == "password123":
 print("Access granted.")
else:
 print("Access denied. Invalid username or password.")
 exit()

age = int(input("What is your age? "))
income = float(input("What is your yearly income? "))
credit_score = int(input("What is your credit score? "))
employed = input("Are you currently employed? (yes/no) ")
collateral = input("Do you have collateral? (yes/no) ")
if collateral == "yes":
    collateral_value = float(input("What is the value of your collateral? "))
    if collateral_value >= 30000:
     print("Collateral value is sufficient for a loan.")
    else:
     collateral_value < 30000
     collateral = "no"
     print("Collateral value is too low for a loan.")
           
if 21 >= age <= 65 and employed == "yes":
    loan_amount = float(input("How much money are you looking to borrow? "))
    if credit_score >= 750:
        if income >= 100000 :
         final_rate = loan_amount // 4.5
         total_value = loan_amount + final_rate
         print("Final rate is 4.5%, total interest amount is: ",final_rate, "Total loan amount with interest is: ",total_value)
        else:
         final_rate = loan_amount // 5.0
         total_value = loan_amount + final_rate
         print("Final rate is 5.0%, total interest amount is: ",final_rate, "Total loan amount with interest is: ",total_value)
    elif 600 <= credit_score < 750: 
        if collateral == "yes":
         final_rate = loan_amount//7.0
         total_value = loan_amount + final_rate
         print("Final rate is 7.0%, total interest amount is: ",final_rate,"Total loan amount with interest is: ",total_value)
        else:
         final_rate = loan_amount // 8.0
         total_value = loan_amount + final_rate
         print("Final rate is 8.0%, total interest amount is: ",final_rate, "Total loan amount with interest is: ",total_value)
    else:
     print("Credit score too low for a loan.")
else:
 print("You need to be 21 years old and employed to apply for a loan.")
