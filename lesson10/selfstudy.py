import csv

YEAR_INDEX = 0
FATALITIES_INDEX = 1

def main():
    filename = "lesson10/accidents.csv"
    
    # 1. Call the function to get the compound dictionary
    # Pass YEAR_INDEX (0) as the key_column_index
    comp_dict = read_crash_dict(filename, YEAR_INDEX)

    # 2. Get input from the user
    user_input = input("Enter a year to look up: ")

    # 3. Look up the year in the dictionary and print the fatalities
    # Hint: Check if user_input is in comp_dict first!

    if user_input in comp_dict:
        re_fata = comp_dict[user_input]

        print(re_fata)
    


def read_crash_dict(filename, key_column_index):
    comp_dict = {}
    
    # Write the code to open the file, skip the header,
    # and build the dictionary (Reference Example 5)
    with open(filename, 'rt') as csv_file:
        reader = csv.reader(csv_file)
        next(reader)

        for raw_list in reader:
            key_column_index = raw_list[YEAR_INDEX]
            comp_dict[key_column_index] = raw_list
    

    return comp_dict


if __name__ == "__main__":
    main()