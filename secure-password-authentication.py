import re
import hashlib
import getpass

# Function to hash password using SHA-256
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Function to validate password strength
def is_strong_password(password):
    if len(password) < 8:
        return False, "Password must be at least 8 characters long."
    if not re.search(r"[A-Z]", password):
        return False, "Password must contain at least one uppercase letter."
    if not re.search(r"[a-z]", password):
        return False, "Password must contain at least one lowercase letter."
    if not re.search(r"[0-9]", password):
        return False, "Password must contain at least one digit."
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return False, "Password must contain at least one special character."
    
    return True, "Strong password."

# Registration function
def register():
    print("\n--- User Registration ---")
    while True:
        password = getpass.getpass("Create a strong password: ")
        valid, message = is_strong_password(password)
        if valid:
            hashed = hash_password(password)
            print("Registration successful! Password securely stored.")
            return hashed
        else:
            print("Error:", message)

# Login function
def login(stored_password_hash):
    print("\n--- User Login ---")
    attempts = 3
    while attempts > 0:
        password = getpass.getpass("Enter your password: ")
        hashed = hash_password(password)
        if hashed == stored_password_hash:
            print("Login successful! Access granted.")
            return True
        else:
            attempts -= 1
            print(f"Incorrect password. Attempts left: {attempts}")
    
    print("Too many failed attempts. Access denied.")
    return False

# Main program
def main():
    print("Welcome to Secure Password Authentication System")
    stored_hash = register()
    login(stored_hash)

if __name__ == "__main__":
    main()
