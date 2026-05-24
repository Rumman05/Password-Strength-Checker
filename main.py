password = input("Please enter your password: ")

def passwordCheck(password):
    # We start by assuming the password is valid
    is_valid = True
    
    # Ensuring the length >= 8
    if len(password) < 8:
        print("Password is too short, please ensure it is at least 8 characters.")
        is_valid = False
    
    # Checking for uppercase letters
    if sum(1 for i in password if i.isupper()) < 1:
        print("Not enough capital letters, please include at least one capital letter.")
        is_valid = False

    # Checking for lowercase letters
    if sum(1 for j in password if j.islower()) < 1:
        print("Not enough lowercase letters, please include at least one lowercase letter.")
        is_valid = False

    # Check for numbers/digits
    if sum(1 for n in password if n.isdigit()) < 1:
        print("Not enough numbers, please include at least one number.")
        is_valid = False

    # Check for special characters
    schars = {"!", "@", "#", "$", "%", "^", "&", "*", "?"}
    if sum(1 for c in password if c in schars) < 1:
        print("Not enough special characters, please include at least one symbol.")
        is_valid = False

    # Final success check
    if is_valid:
        print("Success! Your password meets all strength requirements.")
        
    return is_valid

# Run the function
passwordCheck(password)