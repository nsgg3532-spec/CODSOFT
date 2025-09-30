import random
import string

def password_generator():
    print("---- Password Generator ----")

    # Step 1: User से password length लो
    length = int(input("Enter password length: "))

    # Step 2: Character sets
    lower = string.ascii_lowercase   # abc...
    upper = string.ascii_uppercase   # ABC...
    digits = string.digits           # 0123...
    symbols = string.punctuation     # !@#$%^&*()

    # Step 3: User से पूछो कौन से character चाहिए
    choice = input("Include uppercase letters? (yes/no): ").lower()
    choice2 = input("Include digits? (yes/no): ").lower()
    choice3 = input("Include symbols? (yes/no): ").lower()

    all_chars = lower  # lowercase by default

    if choice == "yes":
        all_chars += upper
    if choice2 == "yes":
        all_chars += digits
    if choice3 == "yes":
        all_chars += symbols

    # Step 4: Password generate करो
    password = "".join(random.choice(all_chars) for _ in range(length))

    print("Generated Password:", password)


# Run program
password_generator()