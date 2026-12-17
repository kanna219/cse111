
print("This program is an implementation of the Rosenberg\nSelf-Esteem Scale. This program will show you ten\nstatements that you could possibly apply to yourself.\nPlease rate how much you agree with each of the\nstatements by responding with one of these four letters:")
print("")
print("D means you strongly disagree with the statement.")
print("d means you disagree with the statement.")
print("a means you agree with the statement.")
print("A means you strongly agree with the statement.")
print("")
print("Please respond to the following statements:")
print("")
    
score = 0

print("1. I feel that I am a person of worth, at least on an equal plane with others.")
q1 = input("   Enter D, d, a, or A: ")
if q1 == "D":
    score += 0
elif q1 == "d":
    score += 1
elif q1 == "a":
    score += 2
else:
    score += 3

print("2. I feel that I have a number of good qualities.")
q2 = input("   Enter D, d, a, or A: ")
if q2 == "D":
    score += 0
elif q2 == "d":
    score += 1
elif q2 == "a":
    score += 2
else:
    score += 3

print("3. All in all, I am inclined to feel that I am a failure.")
q3 = input("   Enter D, d, a, or A: ")
if q3 == "D":
    score += 3
elif q3 == "d":
    score += 2
elif q3 == "a":
    score += 1
else:
    score += 0

print("4. I am able to do things as well as most other people.")
q4 = input("   Enter D, d, a, or A: ")
if q4 == "D":
    score += 0
elif q4 == "d":
    score += 1
elif q4 == "a":
    score += 2
else:
    score += 3

print("5. I feel I do not have much to be proud of. ")
q5 = input("   Enter D, d, a, or A: ")
if q5 == "D":
    score += 3
elif q5 == "d":
    score += 2
elif q5 == "a":
    score += 1
else:
    score += 0

print("6. I take a positive attitude toward myself. ")
q6 = input("   Enter D, d, a, or A: ")
if q6 == "D":
    score += 0
elif q6 == "d":
    score += 1
elif q6 == "a":
    score += 2
else:
    score += 3

print("7. On the whole, I am satisfied with myself. ")
q7 = input("   Enter D, d, a, or A: ")
if q7 == "D":
    score += 0
elif q7 == "d":
    score += 1
elif q7 == "a":
    score += 2
else:
    score += 3

print("8. I wish I could have more respect for myself. ")
q8 = input("   Enter D, d, a, or A: ")
if q8 == "D":
    score += 3
elif q8 == "d":
    score += 2
elif q8 == "a":
    score += 1
else:
    score += 0

print("9. I certainly feel useless at times. ")
q9 = input("   Enter D, d, a, or A: ")
if q9 == "D":
    score += 3
elif q9 == "d":
    score += 2 
elif q9 == "a":
    score += 1
else:
    score += 0

print("10. At times I think I am no good at all. ")
q10 = input("  Enter D, d, a, or A: ")
if q10 == "D":
    score += 3
elif q10 == "d":
    score += 2
elif q10 == "a":
    score += 1
else:
    score += 0

print("")
print(f"Your total score is: {score}")
print("A score below 15 may indicate problematic low self-esteem.")