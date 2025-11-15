import random
import string

def generate_password(length):
    if length < 4:
        return "Password too short! Use at least 4 characters."

    # Define character sets
    letters = string.ascii_letters
    digits = string.digits
    symbols = string.punctuation

    # Combine all characters
    all_chars = letters + digits + symbols

    # Make sure password has at least one of each type
    password = [
        random.choice(letters),
        random.choice(digits),
        random.choice(symbols)
    ]

    # Fill the rest randomly
    password += random.choices(all_chars, k=length - 3)

    # Shuffle the password list
    random.shuffle(password)

    return ''.join(password)

# Ask user for password length
user_length = int(input("Enter password length: "))
new_password = generate_password(user_length)
print("Your random password is:", new_password)
