# Import the datetime class from the datetime
# module so that it can be used in this program.
from datetime import datetime

# Call the now() method to get the current
# date and time as a datetime object from
# the computer's operating system.
current_date_and_time = datetime.now()

# Call the weekday() method to get the day of the
# week from the current_date_and_time object.
day_of_week = current_date_and_time.weekday()

# Print the day of the week for the user to see.
print(day_of_week)

subtotal = float(input("Please enter the subtortal: "))

if subtotal >= 50 and day_of_week == 1 or day_of_week == 2:
    discount = round(subtotal * 0.1, 2)
    print(f"Discount amount:{discount:.2f}")
    subtotal -= discount
    
tax = round(subtotal * 0.06, 2)
print(f"Sales tax amount: {tax:.2f}")

total = subtotal + tax
print(f"Total: {total:.2f}")

