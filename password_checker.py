
password = input("Enter your password: ")

score = 0
missing = []

if len(password) >= 8:
    score += 1
else:
    missing.append("Use at least 8 characters")

if any(char.isupper() for char in password):
    score += 1
else:
    missing.append("Add an uppercase letter")

if any(char.islower() for char in password):
    score += 1
else:
    missing.append("Add a lowercase letter")

if any(char.isdigit() for char in password):
    score += 1
else:
    missing.append("Add a number")

if any(not char.isalnum() for char in password):
    score += 1
else:
    missing.append("Add a special character")

if score <= 2:
    print("\nPassword Strength: WEAK")
elif score <= 4:
    print("\nPassword Strength: MEDIUM")
else:
    print("\nPassword Strength: STRONG")

if missing:
    print("\nMissing requirements:")
    for item in missing:
        print("-", item)
else:
    print("\nAll requirements satisfied!")
