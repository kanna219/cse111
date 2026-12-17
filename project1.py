import mysql.connector
import hashlib
from datetime import datetime

def access_mysql():
    """Access to MySQL database"""
    dataBase = mysql.connector.connect(
    host ="127.0.0.1",
    user ="root",
    passwd ="20times!"
    )

    return dataBase

def creat_database(dataBase):
    """Create a database and tables"""
    # preparing a cursor object
    cursorObject = dataBase.cursor()

    cursorObject.execute("CREATE DATABASE IF NOT EXISTS information")
    print("Database 'information' checked/created successfully.")
    
    cursorObject.execute("USE information")
    
    # creating table 
    user_record = """CREATE TABLE user (
                    user_id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
                    name  VARCHAR(20) NOT NULL,
                    birthdate INT NOT NULL,
                    phone_number VARCHAR(10),
                    city VARCHAR(10),
                    state CHAR(2),
                    password VARCHAR(50)
                    )"""
    
    # table created
    cursorObject.execute(user_record) 
    
    login_record = """CREATE TABLE login_record
                     login_id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
                     user_id INT NOT NULL,
                     login_time DATETIME NOT NULL,
                     ip_adress VARCHAR(15),
                     status VARCHAR(45),
                     FOREIGN KEY (user_id) REFERENCES user(user_id)
                     )"""

    cursorObject.execute(login_record) 

    return user_record, login_record
    # dataBase.close()
    # print("Connection closed. Program finished successfully.")

def insert_into_user_record(dataBase, name, birthdate, phone_number, city, state, password):
    """Get input from user and register user information on user_record table on MySQL"""
    # preparing a cursor object
    cursorObject = dataBase.cursor()
 
    sql = "INSERT INTO user (name, birthdate, phone_number, city, state, password)\
    VALUES (%s, %s, %s, %s, %s, %s)"
    val = (f"{name}", f"{birthdate}", f"{phone_number}", f"{city}", f"{state}", f"{password}")
    
    cursorObject.execute(sql, val)
    dataBase.commit()
    # dataBase.close()

def get_user_information(dataBase):
    """Get new user informatio if user choose 'sign in'"""
    print("\n--- New User Registration ---")
    print("Please enter your information below correctly.")
    name = input("Name: ")
    birthdate = int(input("Birthdate (YYYYMMDD): "))
    phone_number = input("Phone Number: ")
    city = input("City where you live in: ")
    state = input("State where you live in: ")
    # message about complexity requirments for asking to make a strong password
    print("Please enter your password with more than 12 letters")
    print("何か考える ")
    while True:
        password = input("Password (8+ chars, with upper, lower, number): ")
        if password_checker(password):
            print("Strong password accepted!")
            break
        else:
            print("Weak password! Please try another one.")
            
    insert_into_user_record(dataBase, name, birthdate, phone_number, city, state, password)


def password_checker(password):
    """Check if pasword is strong enough"""
    
    """Still working"""
    is_valid = False
    
    
    while not is_valid:
        password = input("Password: ")

        cu = 0
        cl = 0

        for ch in password:
            if ch.isupper():
                cu += 1
            elif ch.lower():
                cl += 1
        if len(password) < 12:
            print("Please include more than 12 letters.")
            not is_valid
        elif cu == 0 and cl == 0:
            print("Please include at least one upper case and lower case.")
        else:
            is_valid

def password_hash(password):
    """Hash password"""
    return hashlib.sha256(password.encode()).hexdigest()

def log_login_information(datebase):
    pass


def main():
    database = access_mysql()
    creat_database(database)

    print("Would you like to sign in? Or you already have an account?")
    print("1. Sign In (Create New Account)")
    print("2. Log In")
    choice = input("Please choose 1 or 2: ")

    is_not_valid = False
    while is_not_valid:
        if choice == "1":
            get_user_information(database)
            not is_not_valid
        elif choice == "2":
            log_login_information(database)
            not is_not_valid
        else:
            print("Invalid choice. Please enter 1 or 2.")
            is_not_valid


    database.close()


if __name__ == "__main__":
    main()

# Create another function to check if there already exist the same account when user sign in.