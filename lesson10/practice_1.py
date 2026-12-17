# Copyright 2020, Brigham Young University-Idaho. All rights reserved.

"""
This program reads assignment scores from a text file
and computes and prints the average of the test scores.
"""
import statistics

def main():
    # TODO: Add a try block and four except blocks to the main function.
    # Each except block should print a helpful error message. The four
    # except blocks should handle these errors:
    # 1. FileNotFoundError
    # 2. PermissionError
    # 3. ValueError
    # 4. ZeroDivisionError
    #
    # Thought questions:
    # At which line should you write the try block?
    # At which lines should you write the except blocks?


    try:
        # Get a file name from the user.
        filename = input("Enter the name of the scores text file: ")

        # Create an empty list that will store all the scores.
        scores_list = []

        linenum = 0
        with open(filename, "rt") as scores_file:

            # For each line of text in the file:
            #     Convert the text to a floating point number.
            #     Add the floating point number to the list of scores.
            for text in scores_file:
                linenum += 1
                score = float(text.strip())
                scores_list.append(score)

        # Call the statistics.mean function
        # to compute the average score.
        avg = statistics.mean(scores_list)

        # Print the average score rounded to
        # one digit after the decimal point.
        print(f"{avg:.1f}")

    except FileNotFoundError:
        print(f"File not found: {filename}")
        print(f"The computer can't find the file named {filename}")
    
    except PermissionError as perm_err:
        print(f"You don't have permission to read the file {filename}")
        print(perm_err)

    except ValueError as val_err:
        print(f"Line {linenum} in file {filename} contains something that is not a nnmber.")
        print(val_err)

    except ZeroDivisionError as zero_err:
        print(f"The file {filename} should contain numbers but it does't contain any.")
        print(zero_err)



# If this file was executed like this:
# > python example.py
# then call the main function. However, if this file
# was simply imported, then skip the call to main.
if __name__ == "__main__":
    main()
