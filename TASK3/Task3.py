import random
import string
length = int(input("Enter password length: "))
print("\nChoose complexity:")
print("1. Letters only")
print("2. Letters + Numbers")
print("3. Letters + Numbers + Symbols")
choice = input("Enter choice (1/2/3): ")
if choice == "1":
    chars = string.ascii_letters
elif choice == "2":
    chars = string.ascii_letters + string.digits
elif choice == "3":
    chars = string.ascii_letters + string.digits + string.punctuation
else:
    print("Invalid choice")
    chars = string.ascii_letters
password = ""
for i in range(length):
    password += random.choice(chars)
print("\nGenerated Password:", password)
