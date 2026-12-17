import mysql.connector
import hashlib
from datetime import datetime
import re
import socket


# --- database access ---
def access_mysql():
    """Access to MySQL database"""
    dataBase = mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        passwd="20times!"
    )
    return dataBase

# --- Sign in, create an account ---
def creat_database(dataBase):
    """Create a database and tables"""
    cursorObject = dataBase.cursor()
    cursorObject.execute("CREATE DATABASE IF NOT EXISTS information")
    cursorObject.execute("USE information")
    

    user_record = """CREATE TABLE IF NOT EXISTS user (
                    user_id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(20) NOT NULL,
                    birthdate INT NOT NULL,
                    phone_number VARCHAR(10),
                    city VARCHAR(10),
                    state CHAR(2),
                    password VARCHAR(64)
                    )"""
    cursorObject.execute(user_record) 
    

    login_record = """CREATE TABLE IF NOT EXISTS login_record (
                     login_id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
                     user_id INT NOT NULL,
                     login_time DATETIME NOT NULL,
                     ip_adress VARCHAR(15),
                     status VARCHAR(45),
                     FOREIGN KEY (user_id) REFERENCES user(user_id)
                     )"""
    cursorObject.execute(login_record) 

    print("Database and tables checked/created successfully.")
    return user_record, login_record

def insert_into_user_record(dataBase, name, birthdate, phone_number, city, state, password):
    """Get input from user and register user information on user_record table on MySQL"""
    try:
        cursorObject = dataBase.cursor()
        cursorObject.execute("USE information")
        
        
        hashed_password = password_hash(password)
    
        sql = """INSERT INTO user (name, birthdate, phone_number, city, state, password)
                VALUES (%s, %s, %s, %s, %s, %s)"""
        val = (name, birthdate, phone_number, city, state, hashed_password)
        
        cursorObject.execute(sql, val)
        dataBase.commit()

    except mysql.connector.Error as connectErr:
        print(f"Failed to register user: {connectErr}")
    except Exception as err:
        print(err)



def get_user_information(dataBase):
    """Get new user information if user choose 'sign in'"""
    print("\n--- New User Registration ---")
    print("Please enter your information below correctly.")

    while True:
        name = input("Name: ")
        if len(name.strip()) > 0:
            break
        print("Name cannot be empty.")

    while True:
        birthdate_input = input("Birthdate (YYYYMMDD): ")
        if check_birthdate_format(birthdate_input):
            try:
                birthdate = int(birthdate_input)
                break
            except ValueError:
                print("Pleas enter numbers only. ")
        else:
            print("Invalid format. Please enter exactly 8 digits.")

    phone_number = input("Phone Number: ")
    city = input("City where you live in: ")
    state = input("State where you live in (2 letters): ")
    
    while True:
        password = input("Password (More than 12 letters, including upper, lower, and number.): ")
        if password_checker(password):
            print("Strong password accepted.")
            break
        else:
            print("Weak password. Please try another one.")
            
    insert_into_user_record(dataBase, name, birthdate, phone_number, city, state, password)

def check_birthdate_format(typed_birthdate):
    """Check if birthdate is typed in correct format with 8 numbers."""
    if len(typed_birthdate) != 8 or not typed_birthdate.isdigit():
        return False
    return True


def password_checker(password):
    """Check if pasword is strong enough"""
    
    is_valid = False
    
    while not is_valid:

        cu = 0
        cl = 0

        for ch in password:
            if ch.isupper():
                cu += 1
            elif ch.islower(): 
                cl += 1

        if len(password) < 12:
            print("Please include more than 12 letters.")
            return False  
        elif cu == 0 or cl == 0:  
            print("Please include at least one upper case and lower case.")
            return False
        else:
            is_valid = True

        re_numbers = re.compile(r"\d")
        return is_valid if (re_numbers.search(password) is not None) else False


def password_hash(password):
    """Hash password"""
    return hashlib.sha256(password.encode()).hexdigest()


# --- Log in, and log attempts to login--- 
def insert_login_log(dataBase, user_id, status):
    try:
        cursorObject = dataBase.cursor()
        cursorObject.execute("USE information")
        
        now = datetime.now()
        hostname = socket.gethostname()
        IPAddr = socket.gethostbyname(hostname)
        
        sql = """INSERT INTO login_record (user_id, login_time, ip_adress, status) 
                 VALUES (%s, %s, %s, %s)"""
        val = (user_id, now, IPAddr, status)
        cursorObject.execute(sql, val)
        dataBase.commit()
    except mysql.connector.Error as err:
        print(f"Failed to log: {err}")

def log_login(database):
    """Insert into a table to record what device trys to log in someone's accoun"""
    print("\n--- User Login ---")
    name_input = input("Name: ")

    try:
        cursorObject = database.cursor()
    
        query = "SELECT * FROM user WHERE name = %s"
        cursorObject.execute(query, (name_input,))  
    
        user = cursorObject.fetchall()

        if not user: 
            print("User name not found.")
            return

        
        person = user[0]
        
        user_id = person[0]
        name = person[1]
        city = person[4]
        state = person[5]
        password = person[6]

        if name_input != name:
            print("User name not found.")
            return

        password_input = input("Password: ")
        hashed_input = password_hash(password_input)

        if hashed_input == password:
            print(f"Welcome back, {name}!")
            print("Your information:")
            print(person)
            insert_login_log(database, user_id, "Success")
        else:
            print("Password is not correct.")
            insert_login_log(database, user_id, "Wrong password")
        
    except mysql.connector.Error as err:
        print(err)
    

def main():
    database = access_mysql()
    creat_database(database)

    while True:
        print("Would you like to sign in? Or you already have an account?")
        print("1. Sign In (Create New Account)")
        print("2. Log In")
        choice = input("Please choose 1 or 2: ")

        if choice == "1":
            get_user_information(database)
            break
        elif choice == "2":
            log_login(database)
            break
        else:
            print("Invalid choice. Please enter 1 or 2.")

    database.close()


if __name__ == "__main__":
    main()