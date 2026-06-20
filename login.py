import getpass
import hashlib
import secrets
import time

# Simple in-memory user "database"
# In production, use a secure database and a strong password hashing algorithm (e.g., bcrypt)
_users = {}

def _hash_password(password: str, salt: bytes) -> str:
    return hashlib.sha256(salt + password.encode('utf-8')).hexdigest()

def create_user(username: str, password: str):
    salt = secrets.token_bytes(16)
    _users[username] = {"salt": salt, "pw_hash": _hash_password(password, salt)}

# Pre-create a demo user
create_user("alice", "wonderland123")

def login(max_attempts: int = 3, lockout_seconds: int = 30):
    attempts = 0
    locked_until = None

    while True:
        # Decision: is account currently locked?
        if locked_until and time.time() < locked_until:
            wait = int(locked_until - time.time())
            print(f"Account locked. Try again in {wait} seconds.")
            time.sleep(min(wait, 5))
            continue
        elif locked_until and time.time() >= locked_until:
            locked_until = None
            attempts = 0

        # Step: prompt for credentials
        username = input("Username: ").strip()
        password = getpass.getpass("Password: ")

        # Step: validate credentials
        user = _users.get(username)
        if not user:
            print("Incorrect username or password.")
            attempts += 1
        else:
            if _hash_password(password, user["salt"]) == user["pw_hash"]:
                # Decision: successful login
                print("Login successful. Access granted.")
                return True
            else:
                print("Incorrect username or password.")
                attempts += 1

        # Decision: exceeded attempts?
        if attempts >= max_attempts:
            locked_until = time.time() + lockout_seconds
            print(f"Too many failed attempts. Account locked for {lockout_seconds} seconds.")

        # If not locked out, loop to prompt again

if __name__ == "__main__":
    login()