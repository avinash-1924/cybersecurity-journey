failed_attempts = 0

for i in range(1, 6):
    status = input("Enter login status (success/failed): ")

    if status == "failed":
        failed_attempts = failed_attempts + 1

print("Total failed login attempts:", failed_attempts)

if failed_attempts >= 3:
    print("Warning: Suspicious login activity!")
else:
    print("Login activity looks normal.")