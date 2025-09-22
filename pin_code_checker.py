import random

pin_code = random.randint(1000, 9999)
user_input = input("Enter a 4-digit PIN code: ")

if len(user_input) != 4 or not user_input.isdigit():
    print("Please enter exactly 4 digits.")
elif int(user_input) == pin_code:
    print("✅ Success, matching entry!")
    print(f"You entered {user_input}, the computer entered {pin_code}")
else:
    print("❌ Failure, non-matching entry.")
    print(f"You entered {user_input}, the computer entered {pin_code}")