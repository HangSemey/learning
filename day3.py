"""Excercise 1 : Countdown

for i in range(10,0,-1):
    print(i)  
print("Backup started!")

"""
"""Excercise 2 : Sum

total = 0

for i in range(1,101):
    total += i
print(total)

"""
"""Excercise 3 : Times table

num = int(input("Enter a number : "))

for i in range(1,11):
    print(f"{num} x {i} = {num*i}")

"""
"""Excercise 4 : Login with 3 attempts

username = "Aneppo"
password = "test-anep-123"
logged_in = False


for attempt in range(3):
    input_username = input("Enter your username : ")
    input_password = input("Enter your password : ")
    if username.lower() == input_username.lower() and password == input_password :
        print("Login successful")
        logged_in = True
        break
    else:
        attempt_left = 2-attempt
        print("Login failed")
        print(f"Attempt left : {attempt_left}")

if logged_in == False:
    print("Account locked")

"""
"""Excercise 5 : Failed Login Counter

attempts = ["success", "failed", "failed", "failed", "failed", "failed", "failed"]

current = 0
longest = 0

for entries in attempts:
    if entries == "failed":
        current += 1
        if current > longest:
            longest = current
    else:
        current = 0
print(longest)

if longest >= 5:
    print("Brute force attempts detected")
elif longest >= 3:
    print("Possible brute force attempts detected")

"""
