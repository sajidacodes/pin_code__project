PIN Code Checker Program Explanation

This program generates a random 4-digit PIN code and asks the user to enter a 4-digit PIN code. Then it checks if the user’s input matches the computer-generated PIN.

Steps of the program:

1. Import the random module:



import random

This module is used to generate random numbers.

2. Generate a random PIN code:



pin_code = random.randint(1000, 9999)

This creates a number from 1000 to 9999 (always 4 digits).

3. Ask the user to enter a PIN code:



user_input = input("Enter a 4-digit PIN code: ")

We take the input as a string to keep any leading zeros, like "0123".

4. Check if the input is valid:



if len(user_input) != 4 or not user_input.isdigit():
    print("Please enter exactly 4 digits.")

This checks that the input has exactly 4 characters and that all characters are digits.

5. Compare the user input with the generated PIN:



elif int(user_input) == pin_code:
    print("✅ Success, matching entry!")
else:
    print("❌ Failure, non-matching entry.")

If the numbers match → success message.
If not → failure message.

6. Show both numbers to the user:



print(f"You entered {user_input}, the computer entered {pin_code}")

This displays the user input and the random PIN for comparison.

Example run:

Enter a 4-digit PIN code: 1234
❌ Failure, non-matching entry.
You entered 1234, the computer entered 5678