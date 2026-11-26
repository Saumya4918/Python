# QUES 1
numbers = [20, 55, 30, 80, 45, 90, 10]
result = [num for num in numbers if num > 50]
print(result)


# QUES 2
numbers = [10, 25, 35, 60, 45, 15, 50, 70]
result = [num for num in numbers if 20 <= num <= 50]
print(result)


# QUES 3
numbers = [10, 15, 20, 30, 45, 50, 60, 75]
result = [num for num in numbers if num % 3 == 0 and num % 5 == 0]
print(result)


# QUES 4
names = ["Amit", "Rahul", "Neha", "Rohit", "Sneha"]
result = [name for name in names if len(name) > 4]
print(result)


# QUES 5
names = ["Amit", "Rahul", "Ankit", "Neha", "Arjun", "Rohit"]
result = [name for name in names if name.startswith("A")]
print(result)


# QUES 6
text = "programming"
vowels = [ch for ch in text if ch.lower() in "aeiou"]
print(vowels)


# QUES 7
data = "Python123Programming456"
digits = [ch for ch in data if ch.isdigit()]
print(digits)


# QUES 8
numbers = [10, 15, 20, 25, 30]
result = ["Even" if num % 2 == 0 else "Odd" for num in numbers]
print(result)


# QUES 9
numbers = [10, -5, 20, -8, 30, -2]
result = [0 if num < 0 else num for num in numbers]
print(result)


# QUES 10
prices = [500, 1200, 800, 2000, 1500]
final_prices = [price * 0.90 if price >= 1000 else price * 0.95 for price in prices]
print(final_prices)


# QUES 11
employees = [
    {"name": "Amit", "salary": 45000},
    {"name": "Rahul", "salary": 60000},
    {"name": "Neha", "salary": 75000},
    {"name": "Rohit", "salary": 35000}
]
high_earners = [emp["name"] for emp in employees if emp["salary"] > 50000]
print(high_earners)


# QUES 12
prices = [499, 1299, 799, 2499, 999, 1599]
expensive = [price for price in prices if price > 1000]
print(expensive)


# QUES 13
prices = [500, 1200, 2500, 3000, 1500, 5000]
discounted = [price * 0.80 for price in prices if price > 2000]
print(discounted)


# QUES 14
transactions = [5000, -2000, 3000, -1000, 7000, -500]
deposits = [t for t in transactions if t > 0]
withdrawals = [t for t in transactions if t < 0]
print("Deposits:", deposits)
print("Withdrawals:", withdrawals)


# QUES 15
students = [
    {"name": "Amit", "marks": 75},
    {"name": "Rahul", "marks": 45},
    {"name": "Neha", "marks": 90},
    {"name": "Rohit", "marks": 55}
]
passed_students = [s["name"] for s in students if s["marks"] >= 60]
print(passed_students)


# QUES 16
employees = [
    {"name": "Amit", "department": "IT"},
    {"name": "Rahul", "department": "HR"},
    {"name": "Neha", "department": "IT"},
    {"name": "Rohit", "department": "Sales"}
]
it_employees = [emp["name"] for emp in employees if emp["department"] == "IT"]
print(it_employees)


# QUES 17
employees = [
    {"name": "Amit", "department": "IT", "salary": 55000},
    {"name": "Rahul", "department": "HR", "salary": 70000},
    {"name": "Neha", "department": "IT", "salary": 80000},
    {"name": "Rohit", "department": "IT", "salary": 45000}
]
result = [emp["name"] for emp in employees if emp["salary"] > 60000 and emp["department"] == "IT"]
print(result)