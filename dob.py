from datetime import datetime


def calculate_age(dob):
    today = datetime.today()
    age = today.year - dob.year
    
    
    if (today.month, today.day) < (dob.month, dob.day):
        age -= 1
        
    return age


dob_input = input("Enter your date of birth (YYYY-MM-DD): ")

try:
    dob = datetime.strptime(dob_input, "%Y-%m-%d")
    age = calculate_age(dob)
    print(f"You are {age} years old.")
except ValueError:
    print("Invalid date format! Please use YYYY-MM-DD.")