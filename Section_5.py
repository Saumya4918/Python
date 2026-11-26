# QUES 1
correct_pin = 1234
entered_pin = 1234
is_active = True
balance = 30000
amount = 22000

if entered_pin != correct_pin:
    print("Incorrect PIN.")
elif not is_active:
    print("Account is inactive.")
elif amount <= 0:
    print("Withdrawal amount must be positive.")
elif amount % 100 != 0:
    print("Withdrawal amount must be a multiple of ₹100.")
elif amount > balance:
    print("Insufficient balance.")
elif balance - amount < 500:
    print("Minimum balance of ₹500 must remain after withdrawal.")
else:
    if amount > 20000:
        print("Extra verification required for withdrawals above ₹20,000.")
    balance -= amount
    print(f"Withdrawal of ₹{amount} successful. Remaining balance: ₹{balance}")


# QUES 2
units = 320
bill = 0

if units <= 100:
    bill = units * 5
elif units <= 200:
    bill = (100 * 5) + ((units - 100) * 7)
elif units <= 300:
    bill = (100 * 5) + (100 * 7) + ((units - 200) * 10)
else:
    bill = (100 * 5) + (100 * 7) + (100 * 10) + ((units - 300) * 15)

if bill > 3000:
    bill += bill * 0.10

print(f"Total Electricity Bill: ₹{bill}")


# QUES 3
experience = 2
salary = 60000
performance = 92
bonus_rate = 0

if experience >= 1:
    if salary >= 50000:
        if performance >= 90:
            bonus_rate = 0.20
        elif performance >= 75:
            bonus_rate = 0.10
        else:
            bonus_rate = 0.05
    else:
        if performance >= 90:
            bonus_rate = 0.15
        else:
            bonus_rate = 0.05
    bonus = salary * bonus_rate
    print(f"Bonus Rate: {int(bonus_rate * 100)}%, Bonus Amount: ₹{bonus}")
else:
    print("Not eligible for bonus (Experience less than 1 year).")


# QUES 4
age = 20
has_learner_license = True
test_score = 75

if age >= 18:
    if has_learner_license:
        if test_score >= 60:
            print("Eligible for Driving License.")
        else:
            print("Not Eligible: Driving test score must be at least 60.")
    else:
        print("Not Eligible: Learner license is required.")
else:
    print("Not Eligible: Applicant must be at least 18 years old.")