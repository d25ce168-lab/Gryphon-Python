
import sqlite3

connection = sqlite3.connect("college.db")
cursor = connection.cursor()

while True:

    print("\n===== DATABASE MANAGEMENT SYSTEM =====")
    print("1. Create Table")
    print("2. Add / Insert Record")
    print("3. Delete Record")
    print("4. Exit")

    choice = input("Enter your choice: ")

    # 1. Create Table
    if choice == "1":

        table = input("Enter table name: ")
        n = int(input("Enter number of columns: "))

        columns = []

        for i in range(n):
            col = input("Enter column name: ")
            dtype = input("Enter data type (INTEGER/TEXT/REAL): ")

            columns.append(f"{col} {dtype}")

        query = f"CREATE TABLE IF NOT EXISTS {table} ({', '.join(columns)})"

        cursor.execute(query)
        connection.commit()

        print("Table created successfully!")

    # 2. Insert Record
    elif choice == "2":

        table = input("Enter table name: ")

        cursor.execute(f"PRAGMA table_info({table})")
        columns = cursor.fetchall()

        if not columns:
            print("Table does not exist!")
            continue

        col_names = [
            col[1] for col in columns
            if col[5] == 0
        ]

        values = []

        for col in col_names:
            value = input(f"Enter {col}: ")
            values.append(value)

        placeholders = ", ".join(["?"] * len(values))
        col_string = ", ".join(col_names)

        query = f"INSERT INTO {table} ({col_string}) VALUES ({placeholders})"

        cursor.execute(query, values)
        connection.commit()

        print("Record inserted successfully!")

    # 3. Delete Record
    elif choice == "3":

        table = input("Enter table name: ")
        column = input("Enter column name for deletion: ")
        value = input("Enter value to delete: ")

        query = f"DELETE FROM {table} WHERE {column} = ?"

        cursor.execute(query, (value,))
        connection.commit()

        if cursor.rowcount > 0:
            print("Record deleted successfully!")
        else:
            print("Record not found!")

    # 4. Exit
    elif choice == "4":

        print("Thank you!")
        break

    else:
        print("Invalid choice!")

connection.close()
