password="shy98694904li"

if len(password) < 6:
    strength = "weak"
elif len(password) <= 10:
    strength = "medium"
else:
    strength = "Strong"
print("password strength is", strength)