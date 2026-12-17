
import json

filename = "students.json"

# Calculate average
def calculate_average(marks):
    return sum(marks) / len(marks)


# Calculate grade
def calculate_grade(average):
    if average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


# Load saved student records
try:
    with open(filename, "r") as file:
        students = json.load(file)

except FileNotFoundError:
    students = []


# Main menu
while True:
    print("\n===== STUDENT MANAGEMENT =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Choose an option: ")

    # Add student
    if choice == "1":
        name = input("Enter student name: ")
        marks = []

        for i in range(4):
            mark = float(input("Enter marks: "))
            marks.append(mark)

        students.append({
            "name": name,
            "marks": marks
        })

        with open(filename, "w") as file:
            json.dump(students, file, indent=4)

        print("Student added successfully!")

    # View students
    elif choice == "2":
        if len(students) == 0:
            print("No students found.")

        else:
            for student in students:
                average = calculate_average(student["marks"])
                grade = calculate_grade(average)

                print("\nName:", student["name"])
                print("Marks:", student["marks"])
                print("Average:", average)
                print("Grade:", grade)

    # Search student
    elif choice == "3":
        search_name = input("Enter student name: ")
        found = False

        for student in students:
            if student["name"].lower() == search_name.lower():

                average = calculate_average(student["marks"])
                grade = calculate_grade(average)

                print("\nStudent found!")
                print("Name:", student["name"])
                print("Marks:", student["marks"])
                print("Average:", average)
                print("Grade:", grade)

                found = True

        if not found:
            print("Student not found.")

    # Exit
    elif choice == "4":
        with open(filename, "w") as file:
            json.dump(students, file, indent=4)

        print("Student records saved. Goodbye!")
        break

    else:
        print("Invalid choice.")
