import time

print("🔐 Insta Brute Force Tool")
username = input("Enter username: ")

# Simulated password list
passwords = ["123456", "password", "insta123", "admin", "letmein"]

for password in passwords:
    print(f"Trying password: {password}")
    time.sleep(1)  # simulate delay
    if password == "insta123":
        print(f"✅ Password found: {password}")
        break
else:
    print("❌ No password matched.")
