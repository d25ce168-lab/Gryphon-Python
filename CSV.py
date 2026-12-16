import csv

employee = [
    [101, "Rax", "IT", 61000],
    [102, "Nat", "HR", 39000],
    [103, "Ak", "Finance", 48000],
    [104, "Pra", "IT", 64999]
]

with open("employee.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["EID", "Name", "Dept.", "Salary"])
    writer.writerows(employee)

print("Employee CSV file created successfully!")