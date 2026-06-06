import string
import secrets
import random

print("=== Random Password Generator ===\n")

# 1. Input Validation Loop
while True:
    try:
        length = int(input("Enter password length (min 8): "))
        if length < 8:
            print("⚠️ Minimum length is 8.")
        else:
            break
    except ValueError:
        print("⚠️ Enter a valid number.")

# 2. Define Character Sets
lowercase = string.ascii_lowercase
uppercase = string.ascii_uppercase
digits = string.digits
punctuation = string.punctuation

all_characters = lowercase + uppercase + digits + punctuation

# 3. Guarantee Complexity
# This ensures at least one of each type is definitely in the password
guaranteed_chars = [
    secrets.choice(lowercase),
    secrets.choice(uppercase),
    secrets.choice(digits),
    secrets.choice(punctuation)
]

# Fill the rest of the remaining length randomly
remaining_length = length - len(guaranteed_chars)
remaining_chars = [secrets.choice(all_characters) for _ in range(remaining_length)]

# Combine both pools
password_pool = guaranteed_chars + remaining_chars

# 4. Shuffle to hide the pattern
password_list = list(password_pool)
random.shuffle(password_list)
password = ''.join(password_list)

# 5. Output
print(f"\n🔐 Your password: {password}")
print(f"✅ Length: {length} characters")

input("\nPress Enter to exit...")