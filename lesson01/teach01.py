"""
The time in seconds that a pendulum takes to swing back and
forth once is given by this formula:
             ____
            / h
    t = 2π / ----
          √  9.81

t is the time in seconds,
π is the constant PI, which is the ratio of the circumference
    of a circle divided by its diameter (use math.pi),
h is the length of the pendulum in meters.

Write a program that prompts a user to enter the length of a
pendulum in meters and then computes and prints the time in
seconds that it takes for that pendulum to swing back and forth.
"""
import math

# Get the length of the pedndulum form the user.
length = float(input("Please enter the length of pendulum (meters): "))

# Compute the time it takes for the pendulum to swimg back and forth.
time = 2 * math.pi * math.sqrt(length / 9.81)

# Display thr time for the user to use.
print(f"Time: {time:.2f} seconds")