# 🧠 SQLite3 Tutorial for Absolute Beginners

A comprehensive, beginner-friendly guide to working with SQLite3 databases in Python. This tutorial covers all essential database operations with practical examples and clear explanations.

## 📚 Table of Contents

- [Overview](#overview)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [What You'll Learn](#what-youll-learn)
- [Getting Started](#getting-started)
- [Core Concepts](#core-concepts)
- [Database Operations](#database-operations)
- [Example Usage](#example-usage)
- [Common Queries](#common-queries)
- [Best Practices](#best-practices)
- [Troubleshooting](#troubleshooting)
- [Additional Resources](#additional-resources)

## 🎯 Overview

This tutorial demonstrates how to use SQLite3, a lightweight, serverless database engine that's perfect for learning SQL and building small to medium-sized applications. The included Python script provides hands-on examples of creating, reading, updating, and deleting data (CRUD operations).

### Why SQLite3?

- ✅ **No setup required** - No separate server installation needed
- ✅ **Lightweight** - Entire database in a single file
- ✅ **Zero configuration** - Works out of the box
- ✅ **Cross-platform** - Runs on Windows, Mac, Linux
- ✅ **Built into Python** - No external dependencies

## 🔧 Prerequisites

- Python 3.x installed on your system
- Basic understanding of Python syntax
- No prior database experience required!

## 💾 Installation

SQLite3 comes pre-installed with Python, so no additional installation is needed!

To verify, run:
```bash
python -c "import sqlite3; print(sqlite3.version)"
```

## 📖 What You'll Learn

By working through this tutorial, you'll learn how to:

1. **Connect** to a SQLite database (or create one)
2. **Create** tables to store data
3. **Insert** single or multiple records
4. **Query** data with various filters and conditions
5. **Update** existing records
6. **Delete** records or entire tables
7. **Sort and limit** results
8. **Use pattern matching** with LIKE operator
9. **Properly close** database connections

## 🚀 Getting Started

1. **Download the tutorial script**
   ```bash
   # Clone or download the script
   wget [your-script-url] -O sqlite_tutorial.py
   ```

2. **Run the script**
   ```bash
   python sqlite_tutorial.py
   ```

3. **A new database file** `my_database.db` will be created in your current directory

## 🧩 Core Concepts

### Database Connection
```python
conn = sqlite3.connect("my_database.db")
```
Creates or opens a database file. The connection object manages all interactions with the database.

### Cursor Object
```python
cursor = conn.cursor()
```
The cursor executes SQL commands and fetches results. Think of it as a pointer that navigates through your database.

### Committing Changes
```python
conn.commit()
```
Saves all changes permanently to the database. Without this, changes are lost!

### Closing Connection
```python
conn.close()
```
Always close the connection when done to free up resources.

## 🛠️ Database Operations

### 1. Creating a Table
```python
cursor.execute("""
    CREATE TABLE IF NOT EXISTS customers (
        first_name TEXT,
        last_name TEXT,
        email TEXT
    )
""")
```

**Data Types in SQLite:**
- `TEXT` - String data
- `INTEGER` - Whole numbers
- `REAL` - Decimal numbers
- `BLOB` - Binary data
- `NULL` - Empty value

### 2. Inserting Data

**Single Record:**
```python
cursor.execute("INSERT INTO customers VALUES ('John', 'Doe', 'john@email.com')")
```

**Multiple Records:**
```python
cursor.executemany("INSERT INTO customers VALUES (?, ?, ?)", many_customers)
```

The `?` placeholders prevent SQL injection attacks!

### 3. Querying Data

**Fetch All Records:**
```python
cursor.execute("SELECT rowid, * FROM customers")
all_customers = cursor.fetchall()
```

**Fetch Methods:**
- `fetchall()` - Returns all matching rows
- `fetchone()` - Returns the first row
- `fetchmany(n)` - Returns n rows

### 4. Updating Records
```python
cursor.execute("""
    UPDATE customers 
    SET first_name = 'Jane' 
    WHERE rowid = 1
""")
```

### 5. Deleting Records
```python
cursor.execute("DELETE FROM customers WHERE rowid = 3")
```

**⚠️ Warning:** Be careful with DELETE! Always use a WHERE clause unless you want to delete all records.

### 6. Dropping Tables
```python
cursor.execute("DROP TABLE customers")
```

**⚠️ Danger Zone:** This permanently deletes the entire table and all its data!

## 💡 Common Queries

### Filtering with WHERE
```python
# Exact match
cursor.execute("SELECT * FROM customers WHERE first_name = 'Jay'")

# Pattern matching
cursor.execute("SELECT * FROM customers WHERE first_name LIKE 'J%'")

# Multiple conditions (AND)
cursor.execute("SELECT * FROM customers WHERE first_name LIKE 'J%' AND last_name = 'Mondal'")

# Multiple conditions (OR)
cursor.execute("SELECT * FROM customers WHERE first_name = 'Jay' OR first_name = 'Aditi'")
```

### Sorting Results
```python
# Ascending order (default)
cursor.execute("SELECT * FROM customers ORDER BY first_name")

# Descending order
cursor.execute("SELECT * FROM customers ORDER BY first_name DESC")

# Multiple columns
cursor.execute("SELECT * FROM customers ORDER BY last_name, first_name")
```

### Limiting Results
```python
# First 5 records
cursor.execute("SELECT * FROM customers LIMIT 5")

# Last 5 records
cursor.execute("SELECT * FROM customers ORDER BY rowid DESC LIMIT 5")
```

### Pattern Matching with LIKE
- `%` - Matches any sequence of characters
- `_` - Matches exactly one character

**Examples:**
- `'J%'` - Starts with J
- `'%mondal%'` - Contains "mondal" anywhere
- `'J_y'` - J, any character, then y (matches "Jay")

## ✨ Best Practices

1. **Always use parameterized queries** to prevent SQL injection:
   ```python
   # ✅ Good
   cursor.execute("SELECT * FROM customers WHERE first_name = ?", (name,))
   
   # ❌ Bad
   cursor.execute(f"SELECT * FROM customers WHERE first_name = '{name}'")
   ```

2. **Use context managers** for automatic connection closing:
   ```python
   with sqlite3.connect("my_database.db") as conn:
       cursor = conn.cursor()
       # Your code here
   # Connection automatically closed
   ```

3. **Use `IF NOT EXISTS`** when creating tables to avoid errors:
   ```python
   CREATE TABLE IF NOT EXISTS customers (...)
   ```

4. **Always commit** after making changes:
   ```python
   conn.commit()
   ```

5. **Handle exceptions** properly:
   ```python
   try:
       cursor.execute("INSERT INTO customers VALUES (?, ?, ?)", data)
       conn.commit()
   except sqlite3.Error as e:
       print(f"An error occurred: {e}")
       conn.rollback()
   ```

## 🔍 Troubleshooting

### Common Issues

**Issue:** `sqlite3.OperationalError: table customers already exists`
- **Solution:** Use `CREATE TABLE IF NOT EXISTS` or drop the existing table first

**Issue:** Changes not saving
- **Solution:** Make sure to call `conn.commit()` after INSERT, UPDATE, or DELETE

**Issue:** `sqlite3.OperationalError: no such table`
- **Solution:** Create the table first before trying to query it

**Issue:** Database file locked
- **Solution:** Ensure you're closing connections properly or only one process is accessing the database

## 🎓 Next Steps

After mastering this tutorial, consider exploring:

- **Primary Keys and Foreign Keys** - Database relationships
- **JOIN operations** - Combining data from multiple tables
- **Indexes** - Speeding up queries
- **Transactions** - Grouping multiple operations
- **Views** - Creating virtual tables
- **Triggers** - Automatic actions on events
- **SQLAlchemy** - Python ORM for database abstraction

## 📚 Additional Resources

- [SQLite Official Documentation](https://www.sqlite.org/docs.html)
- [Python sqlite3 Documentation](https://docs.python.org/3/library/sqlite3.html)
- [SQL Tutorial - W3Schools](https://www.w3schools.com/sql/)
- [DB Browser for SQLite](https://sqlitebrowser.org/) - Visual database tool

## 🤝 Contributing

Found a bug or have a suggestion? Feel free to:
- Open an issue
- Submit a pull request
- Share your improvements

## 📝 License

This tutorial is free to use for educational purposes.

---

**Happy Learning! 🎉**

*This tutorial was created with ❤️ to help absolute beginners master databases using Python and SQLite3.*

## 👨‍💻 Author

**Joy Mondal**  
📍 Kolkata, West Bengal, India  
📧 [jaymondals953@gmail.com](mailto:jaymondals953@gmail.com)  
💻 GitHub: [jayMondal45](https://github.com/jayMondal45)
