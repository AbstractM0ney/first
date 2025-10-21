while True:
    password = input("Enter your password: ")
    score = 0

    if len(password) >= 8:
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.islower() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1

    if score <= 2:
        strength = "Weak"
    elif score == 3 or score == 4:
        strength = "Medium"
    else:
        strength = "Strong"

    print("Password Strength:", strength)

    if strength == "Medium" or strength == "Strong":
        break
    else:
        print("Password is too weak. Please try again.\n")
