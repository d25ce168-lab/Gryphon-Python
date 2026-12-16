
import csv
import os
from pathlib import Path

FILE_PATH = Path("employees.csv")
HEADERS = ["EID", "Name", "Dept", "Salary"]

FILE = "employee.csv"

def initialize():
    if not os.path.exists(FILE):
        with open(FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["EID", "Name", "Dept.", "Salary"])
        print("Employee file initialized successfully!")
    else:
        print("Employee file already exists!")


def read():
    with open(FILE, "r") as f:
        reader = csv.reader(f)

        for row in reader:
            print(row)


def add():
    eid = input("Enter EID: ")
    name = input("Enter Name: ")
    dept = input("Enter Department: ")
    salary = input("Enter Salary: ")

    with open(FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([eid, name, dept, salary])

    print("Employee added successfully!")


def update():
    eid = input("Enter EID to update: ")
    employees = []
    found = False

    with open(FILE, "r") as f:
        reader = csv.reader(f)
        header = next(reader)

        for row in reader:
            if row[0] == eid:
                row[1] = input("Enter new Name: ")
                row[2] = input("Enter new Department: ")
                row[3] = input("Enter new Salary: ")
                found = True

            employees.append(row)

    with open(FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(employees)

    if found:
        print("Employee updated successfully!")
    else:
        print("Employee not found!")


def delete():
    eid = input("Enter EID to delete: ")
    employees = []
    found = False

    with open(FILE, "r") as f:
        reader = csv.reader(f)
        header = next(reader)

        for row in reader:
            if row[0] == eid:
                found = True
            else:
                employees.append(row)

    with open(FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(employees)

    if found:
        print("Employee deleted successfully!")
    else:
        print("Employee not found!")


def search():
    eid = input("Enter EID to search: ")

    with open(FILE, "r") as f:
        reader = csv.reader(f)
        next(reader)

        for row in reader:
            if row[0] == eid:
                print("Employee Found:", row)
                return

    print("Employee not found!")


def exit_program():
    print("Thank you for using Employee Management System!")


while True:
    print("\n===== EMPLOYEE MANAGEMENT SYSTEM =====")
    print("1. Initialize")
    print("2. Read")
    print("3. Add")
    print("4. Update")
    print("5. Delete")
    print("6. Search")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        initialize()
    elif choice == "2":
        read()
    elif choice == "3":
        add()
    elif choice == "4":
        update()
    elif choice == "5":
        delete()
    elif choice == "6":
        search()
    elif choice == "7":
        exit_program()
        break
    else:
        print("Invalid choice!")
