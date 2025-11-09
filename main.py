# --------------------------------------------
# 🧠 SQLite3 Tutorial for Absolute Beginners
# --------------------------------------------

import sqlite3
import time   # just for adding delay when printing (optional)

# 1️⃣ CONNECT TO (OR CREATE) THE DATABASE
# If "my_database.db" doesn’t exist, it will be created automatically.
conn = sqlite3.connect("my_database.db")

# 2️⃣ CREATE A CURSOR OBJECT
# A cursor helps you execute SQL commands like CREATE, INSERT, SELECT, etc.
cursor = conn.cursor()

# 3️⃣ CREATE A TABLE (ONLY IF IT DOESN’T EXIST)
# Think of a table as a spreadsheet with columns.
cursor.execute("""
    CREATE TABLE IF NOT EXISTS customers (
        first_name TEXT,
        last_name TEXT,
        email TEXT
    )
""")

# 4️⃣ SOME SAMPLE DATA
many_customers = [
    ("Jay", "Mondal", "jay.mondal@gmail.com"),
    ("Aditi", "Chakraborty", "aditi.chakraborty@gmail.com"),
    ("Jiten", "Mondal", "jiten.mondal@gmail.com"),
    ("Budhun", "Mondal", "budhun.mondal@gmail.com"),
    ("Mampi", "Mondal", "mampi.mondal@gmail.com"),
    ("Falguni", "Mondal", "falguni.mondal@gmail.com"),
    ("Chandan", "Das", "chandan.das@gmail.com"),
    ("Rima", "Roy", "rima.roy@gmail.com"),
    ("Suman", "Ghosh", "suman.ghosh@gmail.com"),
    ("Priya", "Singh", "priya.singh@gmail.com"),
    ("Rahul", "Sharma", "rahul.sharma@gmail.com"),
    ("Sneha", "Patel", "sneha.patel@gmail.com"),
    ("Ankit", "Kumar", "ankit.kumar@gmail.com"),
    ("Nisha", "Das", "nisha.das@gmail.com"),
    ("Subham", "Mondal", "subham.mondal@gmail.com"),
    ("Tanmoy", "Sarkar", "tanmoy.sarkar@gmail.com"),
    ("Ritika", "Roy", "ritika.roy@gmail.com"),
    ("Debasish", "Paul", "debasish.paul@gmail.com"),
    ("Joy", "Mondal", "joy.mondal@gmail.com"),
    ("Rakesh", "Singh", "rakesh.singh@gmail.com"),
    ("Payel", "Mukherjee", "payel.mukherjee@gmail.com"),
    ("Sumit", "Das", "sumit.das@gmail.com"),
    ("Raj", "Kumar", "raj.kumar@gmail.com"),
    ("Sita", "Rani", "sita.rani@gmail.com"),
    ("Puja", "Saha", "puja.saha@gmail.com"),
    ("Bappa", "Mondal", "bappa.mondal@gmail.com"),
    ("Lina", "Bose", "lina.bose@gmail.com"),
    ("Sourav", "Pal", "sourav.pal@gmail.com"),
    ("Arpita", "Ganguly", "arpita.ganguly@gmail.com"),
    ("Rohit", "Verma", "rohit.verma@gmail.com"),
    ("Anjali", "Mondal", "anjali.mondal@gmail.com"),
    ("Tapan", "Das", "tapan.das@gmail.com"),
    ("Sujata", "Roy", "sujata.roy@gmail.com"),
    ("Kunal", "Saha", "kunal.saha@gmail.com"),
    ("Megha", "Sen", "megha.sen@gmail.com"),
    ("Bibhas", "Mondal", "bibhas.mondal@gmail.com"),
    ("Rohini", "Barman", "rohini.barman@gmail.com"),
    ("Avijit", "Chowdhury", "avijit.chowdhury@gmail.com"),
    ("Rina", "Mondal", "rina.mondal@gmail.com"),
    ("Dip", "Majumder", "dip.majumder@gmail.com"),
    ("Sandeep", "Dasgupta", "sandeep.dasgupta@gmail.com"),
    ("Tithi", "Roy", "tithi.roy@gmail.com"),
    ("Sagnik", "Mondal", "sagnik.mondal@gmail.com"),
    ("Anita", "Pal", "anita.pal@gmail.com"),
    ("Pritam", "Sarkar", "pritam.sarkar@gmail.com"),
    ("Mousumi", "Mitra", "mousumi.mitra@gmail.com"),
    ("Aritra", "Basu", "aritra.basu@gmail.com"),
    ("Tushar", "Mondal", "tushar.mondal@gmail.com"),
    ("Bikash", "Roy", "bikash.roy@gmail.com"),
    ("Koyel", "Dutta", "koyel.dutta@gmail.com"),
    ("Anup", "Mondal", "anup.mondal@gmail.com"),
    ("Shreya", "Sen", "shreya.sen@gmail.com"),
    ("Amit", "Mondal", "amit.mondal@gmail.com")
]


# 5️⃣ INSERTING DATA INTO THE TABLE

# Example 1: Add one record manually
# cursor.execute("INSERT INTO customers VALUES ('Chandan', 'Das', 'chandan69@gmail.com')")

# Example 2: Add multiple records at once using a list
# cursor.executemany("INSERT INTO customers VALUES (?, ?, ?)", many_customers)

# 6️⃣ UPDATING DATA IN THE TABLE
# Example: Change the first name of the record with rowid = 1
# cursor.execute("""
#     UPDATE customers 
#     SET first_name = 'Jay' 
#     WHERE rowid = 1
# """)

# 7️⃣ DELETING DATA
# Example: Delete the record with rowid = 3
# cursor.execute("DELETE FROM customers WHERE rowid = 3")

# 8️⃣ DELETING A WHOLE TABLE (⚠️ Use with care!)
# cursor.execute("DROP TABLE customers")

print("✅ Command executed successfully!")

# 9️⃣ FETCHING (READING) DATA FROM THE TABLE

# Example 1: Fetch all records
cursor.execute("SELECT rowid, * FROM customers")

# Example 2: Fetch and sort data by first_name in descending order
# cursor.execute("SELECT rowid, * FROM customers ORDER BY first_name DESC")

# Example 3: Fetch only records that match specific conditions
# cursor.execute("SELECT rowid, * FROM customers WHERE first_name LIKE 'J%' AND email LIKE 'j%'")
# cursor.execute("SELECT rowid, * FROM customers WHERE first_name LIKE 'J%' OR email LIKE 'j%'")

# Example 4: Fetch only a limited number of rows
# cursor.execute("SELECT rowid, * FROM customers LIMIT 2")  # first 2 records
# cursor.execute("SELECT rowid, * FROM customers ORDER BY rowid DESC LIMIT 2")  # last 2 records

# Get all matching rows
all_customers = cursor.fetchall()

# 10️⃣ DISPLAY THE RESULTS NICELY
print("\n📋 List of Customers:\n")
for customer in all_customers:
    rowid, first_name, last_name, email = customer
    print(f"ID: {rowid} | Name: {first_name} {last_name} | Email: {email}")
    time.sleep(1)  # just to slow down printing for readability

# 11️⃣ SAVE CHANGES AND CLOSE CONNECTION
conn.commit()   # Save all changes
conn.close()    # Close the connection

print("\n✅ Database connection closed successfully!")
