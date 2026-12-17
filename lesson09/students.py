import csv

def read_dictionary(filename, key_column_index):
    """Read the contents of a CSV file into a
    dictionary and return the dictionary.

    Parameters
        filename: the name of the CSV file to read.
    Return: a dictionary that contains
        the contents of the CSV file.
    """

    students_dict = {}

    with open(filename, "rt") as csv_file:
        reader = csv.reader(csv_file)
        next(reader)

        for line in reader:
            i_number = line[key_column_index]
            students_dict[i_number] = line

    return students_dict

def main():
    i_number = input("Please enter an I-Number (xxxxxxxxx): ")

    student_dict = read_dictionary("lesson09/students.csv", 0)
    
    if i_number in student_dict:
        value = student_dict[i_number]
        name = value[1]
        print(name)

    else:
        print("No such student")

if __name__ == "__main__":
    main()
