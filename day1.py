""" Excercise 1

name = input("What is your name ? ")
age = int(input("How old are you ? "))
study = input("What did you study ? ")
print(f"My name is {name}, and I am {age} years old. I studied {study}.")

"""
""" Excercise 2

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print(f"The sum of {num1} and {num2} is {num1 + num2}.")
print(f"The subtraction of {num1} and {num2} is {num1 - num2}.")
print(f"The multiplication of {num1} and {num2} is {num1 * num2}.")
print(f"The division of {num1} and {num2} is {num1 / num2}.")

"""
""" Excercise 3

price = float(input("Enter the price of the product: "))
discount = float(input("Enter the discount percentage: "))
discount_amount = price * (discount / 100)
final_price = price - discount_amount
print(f"The final price after a discount is: RM{final_price:.2f}")
print(f"The customer saved: RM{discount_amount:.2f} ")

"""
""" Excercise 4

runtime = int(input("Enter the number of minutes a backup process ran: "))
hours = runtime // 60
minutes = runtime % 60
print(f"The backup process ran for {hours} hours and {minutes} minutes.")

"""
""" Excercise 5

server = "web-server-01"
ip = "192.168.1.10"
port = 22
print(f"Connecting to {server} at {ip}:{port}")

"""
