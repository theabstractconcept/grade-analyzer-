# -------------------------------------------------------------
# Name: Aditi Roy
# Roll No: 2501830002
# Course: Bsc hons. in cyber security
# Date: 11-Nov-2025
# Experiment Title: Student Marks Analyzer
# -------------------------------------------------------------

import csv

def display_menu():
    print("\n=== Welcome to Student Marks Analyzer ===")
    print("1. Enter student marks manually")
    print("2. Read marks from a CSV file")
    print("3. Exit")
    print("=========================================")

def manual_entry():
    students = {}
    n = int(input("Enter the number of students: "))
    for i in range(n):
        name = input(f"Enter name of student {i+1}: ")
        marks = float(input(f"Enter marks of {name}: "))
        students[name] = marks
    return students

def read_from_csv():
    students = {}
    file_name = input("Enter CSV file name (with .csv extension): ")
    try:
        with open(file_name, mode='r') as file:
            reader = csv.reader(file)
            next(reader)  # skip header if present
            for row in reader:
                if len(row) >= 2:
                    name = row[0]
                    marks = float(row[1])
                    students[name] = marks
        print("CSV file read successfully.")
    except FileNotFoundError:
        print("Error: File not found.")
    except Exception as e:
        print("Error reading CSV:", e)
    return students

def analyze_data(students):
    if not students:
        print("No data to analyze.")
        return

    marks_list = list(students.values())
    top_score = max(marks_list)
    avg_score = sum(marks_list) / len(marks_list)

    pass_count = sum(1 for m in marks_list if m >= 40)
    fail_count = len(marks_list) - pass_count

    print("\n=== Statistical Analysis ===")
    print(f"Top Score: {top_score}")
    print(f"Average Score: {avg_score:.2f}")
    print(f"Pass Count: {pass_count}")
    print(f"Fail Count: {fail_count}")

def assign_grades(students):
    graded_students = {}
    for name, marks in students.items():
        if marks >= 90:
            grade = "A"
        elif marks >= 80:
            grade = "B"
        elif marks >= 70:
            grade = "C"
        elif marks >= 60:
            grade = "D"
        else:
            grade = "F"
        graded_students[name] = (marks, grade)
    return graded_students

def pass_fail_summary(students):
    passed = [name for name, marks in students.items() if marks >= 40]
    failed = [name for name, marks in students.items() if marks < 40]

    print("\n=== Pass/Fail Summary ===")
    print(f"Passed ({len(passed)}): {', '.join(passed) if passed else 'None'}")
    print(f"Failed ({len(failed)}): {', '.join(failed) if failed else 'None'}")

def display_results_table(graded_students):
    print("\n=== Final Results ===")
    print(f"{'Name':<15}{'Marks':<10}{'Grade':<5}")
    print("-" * 32)
    for name, (marks, grade) in graded_students.items():
        print(f"{name:<15}{marks:<10}{grade:<5}")

def export_to_csv(graded_students):
    choice = input("Do you want to export results to CSV? (y/n): ").lower()
    if choice == 'y':
        with open("results.csv", mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["Name", "Marks", "Grade"])
            for name, (marks, grade) in graded_students.items():
                writer.writerow([name, marks, grade])
        print("Results exported to results.csv successfully!")

# ---------------- Main Program Loop ----------------
while True:
    display_menu()
    option = input("Enter your choice (1-3): ")

    if option == '1':
        students = manual_entry()
    elif option == '2':
        students = read_from_csv()
    elif option == '3':
        print("Exiting program... Goodbye!")
        break
    else:
        print("Invalid option. Try again.")
        continue

    if not students:
        continue

    analyze_data(students)
    graded_students = assign_grades(students)
    pass_fail_summary(students)
    display_results_table(graded_students)
    export_to_csv(graded_students)
