def check_age(age):
    if age < 18:
        return "Access denied"
    else:
        return "Access granted"

print(check_age(17))
print(check_age(25))