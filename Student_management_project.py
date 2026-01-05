import csv
import os

# -----------------------------
# Data Container
# -----------------------------
students = []

FILE_NAME = "students.csv"

# -----------------------------
# Load data from CSV (if exists)
# -----------------------------
def load_data():
    if not os.path.exists(FILE_NAME):
        return

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            students.append(row)

# -----------------------------
# Save data to CSV
# -----------------------------
def save_data():
    with open(FILE_NAME, "w", newline="") as file:
        fieldnames = ["roll", "name", "marks", "attendance"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(students)

# -----------------------------
# Show Menu
# -----------------------------
def show_menu():
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

# -----------------------------
# Add Student
# -----------------------------
def add_student():
    roll = input("Enter roll number: ")

    for s in students:
        if s["roll"] == roll:
            print(" Student with this roll number already exists")
            return

    name = input("Enter name: ")
    marks = input("Enter marks: ")
    attendance = input("Enter attendance: ")

    student = {
        "roll": roll,
        "name": name,
        "marks": marks,
        "attendance": attendance
    }

    students.append(student)
    print(" Student added successfully")

# -----------------------------
# View Students
# -----------------------------
def view_students():
    if not students:
        print(" No students found")
        return

    print("\nRoll | Name | Marks | Attendance")
    print("-" * 35)

    for s in students:
        print(f"{s['roll']} | {s['name']} | {s['marks']} | {s['attendance']}")

# -----------------------------
# Search Student
# -----------------------------
def search_student():
    roll = input("Enter roll number to search: ")

    for s in students:
        if s["roll"] == roll:
            print("\nStudent Found:")
            print(s)
            return

    print(" Student not found")

# -----------------------------
# Update Student
# -----------------------------
def update_student():
    roll = input("Enter roll number to update: ")

    for s in students:
        if s["roll"] == roll:
            s["name"] = input("Enter new name: ")
            s["marks"] = input("Enter new marks: ")
            s["attendance"] = input("Enter new attendance: ")
            print(" Student updated successfully")
            return

    print(" Student not found")

# -----------------------------
# Delete Student
# -----------------------------
def delete_student():
    roll = input("Enter roll number to delete: ")

    for s in students:
        if s["roll"] == roll:
            students.remove(s)
            print(" Student deleted successfully")
            return

    print(" Student not found")

# -----------------------------
# Main Program
# -----------------------------
load_data()

while True:
    show_menu()
    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        save_data()
        print(" Data saved. Exiting program...")
        break

    else:
        print(" Invalid choice, please try again")
 