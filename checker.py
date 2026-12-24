from getpass import getpass

COMMON = {"password", "123456", "123456789", "qwerty", "abc123", "password123"}

def check(pw):
    tips = []
    if len(pw) < 12:
        tips.append("Use at least 12 characters")
    if not any(c.islower() for c in pw):
        tips.append("Add a lowercase letter")
    if not any(c.isupper() for c in pw):
        tips.append("Add an uppercase letter")
    if not any(c.isdigit() for c in pw):
        tips.append("Add a number")
    if all(c.isalnum() for c in pw):
        tips.append("Add a symbol")

    if pw.lower() in COMMON:
        return "Weak", ["This is a very common password"] + tips
    if not tips:
        return "Strong", tips
    if len(pw) >= 8 and len(tips) <= 2:
        return "Medium", tips
    return "Weak", tips

rating, tips = check(getpass("Enter a password: "))
print("Strength:", rating)
for tip in tips:
    print("-", tip)