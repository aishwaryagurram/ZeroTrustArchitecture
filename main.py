# main.py
from collector import collect_data
from encryptor import encrypt_data, generate_key
from monitor import monitor_activity

def authenticate_user(user):
    allowed_users = ["Alice", "Bob"]
    return user in allowed_users

def main():
    print("=== Zero Trust Security Demo ===")
    user = input("Enter username: ")

    if not authenticate_user(user):
        print("[System] Access denied. Unauthorized user.")
        return

    # Step 1: Collect Data
    data = collect_data()

    # Step 2: Encrypt Data
    key = generate_key()
    encrypted_data = encrypt_data(data, key)
    print("[Encryptor] Encrypted traffic:", encrypted_data)

    # Step 3: Monitor & Verify
    monitor_activity(user, "Access_Server")

if __name__ == "__main__":
    main()
