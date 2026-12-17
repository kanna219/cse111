def main():
    staff_dict = {
        "E10": ["Alice", "Sales"],
        "E20": ["Bob", "Enginnering"]    
    }

    find_id = input("Enter employee ID to find: ")
    result = find_employee(staff_dict, find_id)
    print(result)

def find_employee(employee_dict, target_id):
    if target_id in employee_dict:
        date_list = employee_dict[target_id]

        name = date_list[0]
        dept = date_list[1]

        return f"Match found: {name} in {dept}"
    
    else:
        return f"Employee ID not found"
    
main()