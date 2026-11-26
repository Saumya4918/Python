#ATM Withdrawal Write a Python program for ATM withdrawal. Conditions: - Check whether the PIN is correct. - If the PIN is correct, check whether the withdrawal amount is a multiple of 100. - If it is, check whether the balance is sufficient. - If sufficient, withdraw the amount. - Otherwise, print "Insufficient Balance". - If the PIN is incorrect, print "Invalid PIN". 
pin = 1234
balance = 5000

user_pin = int(input("Enter your PIN: "))

if user_pin == pin:
    amount = int(input("Enter withdrawal amount: "))

    if amount % 100 == 0:
        if amount <= balance:
            balance = balance - amount
            print("Withdrawal Successful!")
            print("Remaining Balance:", balance)
        else:
            print("Insufficient Balance")
    else:
        print("Amount must be a multiple of 100")

else:
    print("Invalid PIN")

#Student Result System Write a program that takes marks of 3 subjects. Conditions: - If every subject has marks >= 40, calculate the percentage. - If percentage >= 75, print "Distinction". - If percentage >= 60, print "First Division". - If percentage >= 50, print "Second Division". - Otherwise, print "Pass". - If any subject is below 40, print "Fail". 
m1 = int(input("Enter marks of Subject 1: "))
m2 = int(input("Enter marks of Subject 2: "))
m3 = int(input("Enter marks of Subject 3: "))

if m1 >= 40 and m2 >= 40 and m3 >= 40:

    total = m1 + m2 + m3
    percentage = total / 3

    print("Percentage:", percentage)

    if percentage >= 75:
        print("Distinction")

    elif percentage >= 60:
        print("First Division")

    elif percentage >= 50:
        print("Second Division")

    else:
        print("Pass")

else:
    print("Fail")


# Bank Loan Eligibility A bank gives a loan based on the following conditions: - Age must be >= 21. - If age is valid, salary must be >= ₹25,000. - If salary is valid: - Credit score >= 750: Loan approved. - Credit score >= 650: Loan approved with higher interest. - Otherwise: Loan rejected. 
age = int(input("Enter your age: "))
salary = int(input("Enter your monthly salary: "))
credit_score = int(input("Enter your credit score: "))

if age >= 21:

    if salary >= 25000:

        if credit_score >= 750:
            print("Loan Approved")

        elif credit_score >= 650:
            print("Loan Approved with Higher Interest")

        else:
            print("Loan Rejected")

    else:
        print("Salary is too low. Loan Rejected")

else:
    print("Age is not valid. Loan Rejected")


#E-Commerce Discount An online shopping website provides discounts based on the following conditions: - If cart amount >= ₹5,000: - If the customer is a premium member, discount = 20%. - Otherwise, discount = 10%. - If cart amount < ₹5,000: - If the customer is a premium member, discount = 5%. - Otherwise, no discount. - Print the final amount. 
amount = float(input("Enter cart amount: "))
premium = input("Are you a premium member? (yes/no): ")

if amount >= 5000:

    if premium == "yes":
        discount = 20

    else:
        discount = 10

else:

    if premium == "yes":
        discount = 5

    else:
        discount = 0

discount_amount = amount * discount / 100
final_amount = amount - discount_amount

print("Cart Amount:", amount)
print("Discount:", discount, "%")
print("Discount Amount:", discount_amount)
print("Final Amount:", final_amount)


#Login + Role-Based Access Create a login system. Conditions: - Check username. - If username is correct, check password. - If password is correct, check role: - "admin" -> Full Access - "teacher" -> Teacher Dashboard - "student" -> Student Dashboard - Anything else -> Invalid Role - Wrong password -> "Wrong Password" - Wrong username -> "Invalid Username" 
username = "admin123"
password = "admin@123"
role = "admin"

user = input("Enter username: ")

if user == username:

    passw = input("Enter password: ")

    if passw == password:

        if role == "admin":
            print("Full Access")

        elif role == "teacher":
            print("Teacher Dashboard")

        elif role == "student":
            print("Student Dashboard")

        else:
            print("Invalid Role")

    else:
        print("Wrong Password")

else:
    print("Invalid Username")



#Movie Ticket Booking Create a ticket booking system. Conditions: - Check whether seats are available. - If seats are available, check customer age: - Age < 5 -> Free - Age 5-12 -> 50% discount - Age > 60 -> 30% discount - Otherwise -> Full price - If no seats are available, print "House Full". 
seats = int(input("Enter available seats: "))

if seats > 0:

    age = int(input("Enter customer age: "))
    price = 200

    if age < 5:
        discount = 100

    elif age <= 12:
        discount = 50

    elif age > 60:
        discount = 30

    else:
        discount = 0

    discount_amount = price * discount / 100
    final_price = price - discount_amount

    seats = seats - 1

    print("Ticket Booked Successfully!")
    print("Ticket Price:", price)
    print("Discount:", discount, "%")
    print("Final Ticket Price:", final_price)
    print("Remaining Seats:", seats)

else:
    print("House Full")


# Electricity Bill Conditions: - 0-100 units -> ₹5/unit - 101-200 units -> ₹7/unit - 201-300 units -> ₹10/unit - Above 300 units -> ₹15/unit - Additionally, if bill > ₹3,000, add a 10% surcharge. 
units = int(input("Enter electricity units: "))

if units <= 100:
    bill = units * 5

elif units <= 200:
    bill = units * 7

elif units <= 300:
    bill = units * 10

else:
    bill = units * 15

print("Original Bill:", bill)

if bill > 3000:
    surcharge = bill * 10 / 100
    bill = bill + surcharge

else:
    surcharge = 0

print("Surcharge:", surcharge)
print("Total Electricity Bill:", bill)


# Employee Bonus Conditions: - If experience >= 1 year and salary >= ₹50,000: - Performance >= 90 -> 20% bonus - Performance >= 75 -> 10% bonus - Otherwise -> 5% bonus - If salary < ₹50,000: - Performance >= 90 -> 15% bonus - Otherwise -> 5% bonus 
experience = int(input("Enter experience in years: "))
salary = int(input("Enter salary: "))
performance = int(input("Enter performance score: "))

if experience >= 1:

    if salary >= 50000:

        if performance >= 90:
            bonus = 20

        elif performance >= 75:
            bonus = 10

        else:
            bonus = 5

    else:

        if performance >= 90:
            bonus = 15

        else:
            bonus = 5

else:
    bonus = 0

bonus_amount = salary * bonus / 100
final_salary = salary + bonus_amount

print("Bonus Percentage:", bonus, "%")
print("Bonus Amount:", bonus_amount)
print("Final Salary:", final_salary)


#Driving License Conditions: - Age >= 18. - Check whether a learner license is available. - Driving test score >= 60.
age = int(input("Enter your age: "))

if age >= 18:

    learner = input("Do you have a learner license? (yes/no): ")

    if learner == "yes":

        score = int(input("Enter your driving test score: "))

        if score >= 60:
            print("Driving License Approved")

        else:
            print("Driving Test Failed")

    else:
        print("Learner License Required")

else:
    print("Not Eligible: Age must be 18 or above")


#ATM - Difficult Challenge Conditions: - PIN must be correct. - Account must be active. - Amount must be positive. - Amount must be a multiple of ₹100. - Balance must be sufficient. - After withdrawal, a minimum balance of ₹500 must remain. - Amount > ₹20,000 -> Extra verification. 
    pin = 1234
balance = 30000
active = True

user_pin = int(input("Enter your PIN: "))

if user_pin == pin:

    if active == True:

        amount = int(input("Enter withdrawal amount: "))

        if amount > 0:

            if amount % 100 == 0:

                if amount > 20000:
                    verify = input("Extra verification required. Enter yes/no: ")

                    if verify != "yes":
                        print("Verification Failed")

                    elif amount <= balance - 500:
                        balance = balance - amount
                        print("Withdrawal Successful")
                        print("Remaining Balance:", balance)

                    else:
                        print("Insufficient Balance or Minimum Balance Required")

                elif amount <= balance - 500:
                    balance = balance - amount
                    print("Withdrawal Successful")
                    print("Remaining Balance:", balance)

                else:
                    print("Insufficient Balance or Minimum Balance Required")

            else:
                print("Amount must be a multiple of 100")

        else:
            print("Amount must be positive")

    else:
        print("Account is Inactive")

else:
    print("Invalid PIN")



#