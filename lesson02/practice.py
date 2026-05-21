"""
CSE 111
Lesson 2 - Calling Functions
Author: [Your Name Here]

Description:
Practice calling built-in functions and standard library functions.

Instructions:
Write a program that:

1. Asks the user to enter a sentence.
   - Prints the length of the sentence.
   - Prints the sentence in uppercase.
   - Prints the sentence in lowercase.
   - Prints the number of words in the sentence.
     (Hint: Use .split() and len())

2. Asks the user to enter a number.
   - Prints the square root of the number.
   - Prints the number rounded to 2 decimal places.
   - Prints the absolute value of the number.

3. (Stretch) Ask for two numbers and check if they are
   close using math.isclose() with abs_tol=0.01.

Example run:
Enter a sentence: this is a sentence
Length of sentence: 18
Uppercase: THIS IS A SENTENCE
Lowercase: this is a sentence
Number of words: 4
Enter a number: -5
Square root of absolute value: 2.24
Rounded number: -5.0
Absolute value: 5.0
Enter first number: 1.0001
Enter second number: 1.001
1.0001 and 1.001 are close.
"""

# Import necessary module
import math

# Step 1: Ask the user to enter a sentence.
# TODO: Get user input
sentence = input("Please enter a sentence: ")

# TODO: Print length of sentence
length = len(sentence)

# TODO: Print sentence in uppercase
up = sentence.upper()
print(up)

# print(sentence.upper())

# TODO: Print sentence in lowercase
low = sentence.lower()
print(low)

# TODO: Print number of words in the sentence
words_list = sentence.split()
number_of_words = len(words_list)
print(f"Number of words in the sentence: {number_of_words}")

# Step 2: Ask the user to enter a number.
# TODO: Get user input and convert to float
number = float(input("Please enter a number: "))

# TODO: Print square root (be sure to use abs() first if needed)
absolute = abs(number)
sqrt = math.sqrt(absolute)

# TODO: Print number rounded to 2 decimal places
rounded = round(number, 2)
print(f"The rounded number is {sqrt:.2f}")

# TODO: Print absolute value of the number
print(absolute)

# (Stretch) Step 3: Ask for two numbers and check if they are close.
# TODO: Get two numbers
number1 = float(input("Please enter a number: "))
number2 = float(input("Please enter one more number: "))

# TODO: Use math.isclose() to compare them

# TODO: Print whether they are close
