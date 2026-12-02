import random
import string

print("===== RANDOM PASSWORD GENERATOR =====")

try:
    length = int(input("Enter password length: "))

    if length <= 0:
        print("Please enter a positive number.")

    else:
        characters = string.ascii_letters + string.digits

        password = ""

        for i in range(length):
            password += random.choice(characters)

        print("\nGenerated Password:", password)
        print("Password Length:", len(password))

except ValueError:
    print("Invalid input! Please enter a whole number.")