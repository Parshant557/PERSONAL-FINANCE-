# utils/auth.py

import hashlib


# -----------------------------
# Password Hashing
# -----------------------------
def hash_password(password):
    """
    Convert plain password into SHA256 hash.
    """
    return hashlib.sha256(password.encode()).hexdigest()


# -----------------------------
# Verify Password
# -----------------------------
def verify_password(password, hashed_password):
    """
    Compare entered password with stored hash.
    """
    return hash_password(password) == hashed_password


# -----------------------------
# Password Validation
# -----------------------------
def validate_password(password):
    """
    Password must contain:
    - Minimum 6 characters
    """

    if len(password) < 6:
        return False, "Password must be at least 6 characters."

    return True, "Valid Password"


# -----------------------------
# Username Validation
# -----------------------------
def validate_username(username):

    username = username.strip()

    if username == "":
        return False, "Username cannot be empty."

    if len(username) < 3:
        return False, "Username should contain at least 3 characters."

    return True, "Valid Username"


# -----------------------------
# Gmail Validation
# -----------------------------
def validate_email(email):

    if email == "":
        return True, "Optional"

    if "@" not in email or "." not in email:
        return False, "Invalid Gmail"

    return True, "Valid Gmail"