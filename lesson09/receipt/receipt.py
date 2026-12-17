import csv

# Import the datetime class from the datetime
# module so that it can be used in this program.
from datetime import datetime

def read_dictionary(filename, key_column_index):
    """Open the products.csv file and read its rows into a compound dictionary"""

    dictionary = {}

    with open (filename, "rt") as csv_file:
        reader = csv.reader(csv_file)
        next(reader)

        for row_list in reader:
            product_no = row_list[key_column_index]
            dictionary[product_no] = row_list

    return dictionary

def process_request(filename, products_dict, today):
    """open the request.csv file and read and process each row. Use the requested product number to find the corresponding item in the products_dict."""
    with open(filename, "rt") as csv_file:
        reader = csv.reader(csv_file)
        next(reader)

        item_total = 0
        subtotal = 0
        discount = 0

        for row_list in reader:
            product_no = row_list[0]
            quantity = int(row_list[1])

            # if product_no in products_dict:
            product_info = products_dict[product_no]
            name = product_info[1]
            price = float(product_info[2])
            item_total += quantity
            subtotal += quantity * price
            print(f"{name}: {quantity} @ {price}")

        weekday = today.weekday()
        if weekday == 1 or weekday == 2:
            discount = subtotal * 0.1
            subtotal -= discount


    sales_tax = subtotal * 0.06
    total_price = subtotal + sales_tax
    
        
    print()
    print(f"Number of Items: {item_total}")

    if discount > 0:
        print(f"Discount: -{discount:.2f}")

    print(f"Subtotal: {subtotal:.2f}")
    print(f"Sales Tax: {sales_tax:.2f}")
    print(f"Total: {total_price:.2f}")

def main():
    try:

        # Call the now() method to get the current
        # date and time as a datetime object from
        # the computer's operating system.
        current_date_and_time = datetime.now()

        products_dict = read_dictionary("lesson09/receipt/products.csv", 0)

        print()
        print("Inkom Emporium")
        print()
        process_request("lesson09/receipt/request.csv", products_dict, current_date_and_time)
        print()
        print("Thank you for shopping at the Inkom Emporium.")
        # Use an f-string to print the current
        # day of the week and the current time.
        print(f"{current_date_and_time:%c}")

    except KeyError as key_err:
        print("Error: unknown product ID in the request.csv file")
        print(key_err)
    except FileNotFoundError as not_found_err:
        print("Error: missing file")
        print(not_found_err)
if __name__ == "__main__":
    main()


