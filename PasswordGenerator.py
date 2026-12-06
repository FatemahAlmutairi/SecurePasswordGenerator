import secrets
import string

print("== Secure Password Generator ==")

while True:
	try:
		len = int(input("\nHow lone the password should be?"))
		if len >= 8:
			break
		print("The password must be at least 8 characters.")
	except ValueError:
		print("Invalid input. Please enter a number.")

all_chars = string.ascii_letters + string.digits + string.punctuation
password = ''.join(secrets.choice(all_chars) for _ in range(len))

print(f"\nYour password is:{password}")
