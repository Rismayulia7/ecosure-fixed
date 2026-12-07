"""
Run this once, locally, to generate the value to paste into
.streamlit/secrets.toml as HR_ADMIN_PASSWORD_HASH.

Usage:
    python generate_hr_password_hash.py
    (then enter the desired HR password when prompted -- it is never echoed
    or written to disk by this script)

This uses the exact same make_hashes() implementation that ships in the
patched app_after.py, so the value produced here will match what
check_hashes() expects at login time.
"""
import getpass
import hashlib
import secrets

PBKDF2_ITERATIONS = 210_000

def make_hashes(password: str) -> str:
    salt = secrets.token_bytes(16)
    dk = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, PBKDF2_ITERATIONS)
    return f"pbkdf2_sha256${PBKDF2_ITERATIONS}${salt.hex()}${dk.hex()}"

if __name__ == "__main__":
    pw = getpass.getpass("Enter the new HR admin password (input hidden): ")
    pw2 = getpass.getpass("Confirm password: ")
    if pw != pw2:
        print("Passwords did not match. Nothing was generated.")
    elif len(pw) < 8:
        print("Password must be at least 8 characters.")
    else:
        print("\nAdd this line to .streamlit/secrets.toml:\n")
        print(f'HR_ADMIN_PASSWORD_HASH = "{make_hashes(pw)}"')
        print("\nDo not commit .streamlit/secrets.toml to version control.")
