import mysql.connector
 
try:
    dataBase = mysql.connector.connect(
    host ="127.0.0.1",
    user ="root",
    passwd ="20times!"
    )

    # preparing a cursor object
    cursorObject = dataBase.cursor()

    cursorObject.execute("CREATE DATABASE IF NOT EXISTS gfg")
    print("Database 'gfg' checked/created successfully.")
    
    cursorObject.execute("USE gfg")
    
    # creating table 
    studentRecord = """CREATE TABLE STUDENT (
                    NAME  VARCHAR(20) NOT NULL,
                    BRANCH VARCHAR(50),
                    ROLL INT NOT NULL,
                    SECTION VARCHAR(5),
                    AGE INT
                    )"""
    
    # table created
    cursorObject.execute(studentRecord) 
    print("STUDENT table checked/created successfully!")
    dataBase.close()
    print("Connection closed. Program finished successfully.")

except mysql.connector.Error as err:
    print(f"An error occurred: {err}")