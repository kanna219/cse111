import math
from datetime import datetime

width = float(input("Enter the width of the tire in mm (ex 205): "))
aspect = float(input("Enter the aspect ratio of the tire (ex 60): "))
diameter = float(input("Enter the diameter of the wheel in inches (ex 15): "))
print()

volume = math.pi * width ** 2 * aspect * (width * aspect + 2540 * diameter) / 10 ** 10

print(f"The approximate volume is {volume:.2f} liters")

current_date_and_time = datetime.now()

buy = input("Do you want to buy tires with these dimensions? (yes/no): ").lower()

with open("volumes.txt", "at") as volumes_file:

    if buy == "yes":
        phone_number = input("Please enter your phone number: ")
        print(f"{current_date_and_time:%Y-%m-%d}, {width:.0f}, {aspect:.0f}, {diameter:.0f}, {volume:.2f}, {phone_number}", file=volumes_file)

    else:
        print(f"{current_date_and_time:%Y-%m-%d}, {width:.0f}, {aspect:.0f}, {diameter:.0f}, {volume:.2f}", file=volumes_file)