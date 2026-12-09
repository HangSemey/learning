"""Excercise 1 : Fix backup runtime program

runtime = int(input("Enter the number of minutes a backup process ran: "))
hours = runtime // 60
minutes = runtime % 60

if hours == 1:
    hours_word = "hour"
else:
    hours_word = "hours"

if minutes == 1:
    minutes_word = "minute"
else:
    minutes_word = "minutes"

print(f"The backup process ran for {hours} {hours_word} and {minutes} {minutes_word}.")

"""
"""Excercise 2 : Age checker

age = int(input("Enter your age : "))

if age < 1:
    print("Invalid age")
elif age < 13:
    print("Child")
elif age <= 19:
    print("Teenager")
elif age <= 59:
    print("Adult")
else:
    print("Senior")

"""
"""Excercise 3 : Even or Odd

num = int(input("Enter a number : "))
remainder = num % 2

if remainder == 0:
    print("It's an even number")
else:
    print("It's an odd number")

"""
"""Excercise 4 : Login system

username = "Aneppo"
password = "test-anep-123"

input_username = input("Enter your username : ")
input_password = input("Enter your password : ")

if username.lower() == input_username.lower() and password == input_password :
    print("Login successful")
else:
    print("Login failed")

"""
"""Excercise 5 : Password strength checker

pw = input("Enter password : ")
strong = True

if len(pw) < 8 :
    strong = False
    print("Too Short")

if not ("@" in pw or "#" in pw or "!" in pw):
    strong = False
    print("Dont Have symbol")
    
if  "password" in pw.lower():
    strong = False
    print("Not unique")

if strong == True:
    print("Your password is strong")
else:
    print("Your password is weak")

"""
