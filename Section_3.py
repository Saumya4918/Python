
# QUES 1
students = {
    "Rahul": 75,
    "Amit": 32,
    "Priya": 88,
    "Neha": 39,
    "Rohit": 55
}

for name, marks in students.items():
    if marks >= 40:
        print(f"{name}: Pass")
    else:
        print(f"{name}: Fail")


# QUES 2
students = {
    "Rahul": 85,
    "Amit": 35,
    "Priya": 72,
    "Neha": 48
}

for name, marks in students.items():
    if marks >= 40:
        if marks >= 80:
            print(f"{name}: Excellent")
        elif marks >= 60:
            print(f"{name}: Good")
        else:
            print(f"{name}: Average")
    else:
        print(f"{name}: Fail")


# QUES 3
products = {
    "Laptop": 10,
    "Mouse": 3,
    "Keyboard": 0,
    "Monitor": 7,
    "Printer": 2
}

for item, stock in products.items():
    if stock > 0:
        if stock <= 5:
            print(f"{item}: Low Stock")
        else:
            print(f"{item}: Available")
    else:
        print(f"{item}: Out of Stock")


# QUES 4
employees = {
    "Rahul": {"salary": 60000, "department": "IT"},
    "Amit": {"salary": 40000, "department": "HR"},
    "Priya": {"salary": 70000, "department": "IT"},
    "Neha": {"salary": 45000, "department": "Finance"}
}

for name, details in employees.items():
    salary = details["salary"]
    dept = details["department"]
    
    if salary >= 50000:
        if dept == "IT":
            print(f"{name}: Senior IT Employee")
        elif dept == "HR":
            print(f"{name}: Senior HR Employee")
        else:
            print(f"{name}: Senior Employee")
    else:
        print(f"{name}: Junior Employee")


# QUES 5
data = {
    "a": 10,
    "b": 15,
    "c": 25,
    "d": 30,
    "e": 40
}

for key, value in data.items():
    if value % 2 == 0:
        if value > 20:
            print(f"{key} ({value}): Large Even")
        else:
            print(f"{key} ({value}): Even")
    else:
        print(f"{key} ({value}): Odd")


# QUES 6
products = {
    "Mobile": 15000,
    "Mouse": 500,
    "Laptop": 60000,
    "Keyboard": 1200
}

for item, price in products.items():
    if price >= 5000:
        print(f"{item}: Premium Product")
    elif price >= 1000:
        print(f"{item}: Expensive Product")
    else:
        print(f"{item}: Affordable Product")


# QUES 7
students = {
    "Rahul": {"attendance": 85, "marks": 70},
    "Amit": {"attendance": 60, "marks": 80},
    "Priya": {"attendance": 90, "marks": 35},
    "Neha": {"attendance": 78, "marks": 55}
}

for name, details in students.items():
    attendance = details["attendance"]
    marks = details["marks"]
    
    if attendance >= 75:
        if marks >= 40:
            print(f"{name}: Eligible")
        else:
            print(f"{name}: Failed in Exam")
    else:
        print(f"{name}: Not Eligible")


# QUES 8
accounts = {
    "Rahul": 25000,
    "Amit": 5000,
    "Priya": 0,
    "Neha": -2000
}

for name, balance in accounts.items():
    if balance >= 10000:
        print(f"{name}: Premium Account")
    elif balance > 0:
        print(f"{name}: Regular Account")
    elif balance == 0:
        print(f"{name}: No Balance")
    else:
        print(f"{name}: Overdraft")


# QUES 9
# Sample data created as none was provided in Question 9
employees = {
    "Rahul": {"salary": 65000, "experience": 6},
    "Amit": {"salary": 55000, "experience": 3},
    "Priya": {"salary": 42000, "experience": 4},
    "Neha": {"salary": 35000, "experience": 1}
}

for name, details in employees.items():
    salary = details["salary"]
    exp = details["experience"]
    
    if salary >= 50000:
        if exp >= 5:
            print(f"{name}: Senior")
        else:
            print(f"{name}: Mid-Level")
    else:
        if exp >= 3:
            print(f"{name}: Experienced Junior")
        else:
            print(f"{name}: Fresher/Junior")


# QUES 10
students = {
    "Rahul": {"marks": 85, "attendance": 90},
    "Amit": {"marks": 35, "attendance": 80},
    "Priya": {"marks": 65, "attendance": 70},
    "Neha": {"marks": 45, "attendance": 85},
    "Rohit": {"marks": 90, "attendance": 60}
}

for name, details in students.items():
    marks = details["marks"]
    attendance = details["attendance"]
    
    if attendance < 75:
        print(f"{name} Not Eligible")
    else:
        if marks >= 80:
            print(f"{name} Distinction")
        elif marks >= 60:
            print(f"{name} First Division")
        elif marks >= 40:
            print(f"{name} Pass")
        else:
            print(f"{name} Fail")