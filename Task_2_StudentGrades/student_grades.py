students = {
    "Arun": "A",
    "Priya": "B",
    "Rahul": "C",
    "Venma": "A",
    "Deva": "A"  
}

print("Student Grade Management System")

print("\n1. Add Student")
print("2. Update Student Grade")
print("3. Display All Grades")

choice = int(input("\nEnter your choice: "))

if choice == 1:

    name = input("Enter student name: ")
    grade = input("Enter student grade: ")

    if name in students:
        print("Student already exists!")

    else:
        students[name] = grade
        print("Student added successfully!")

elif choice == 2:

    name = input("Enter student name: ")

    if name in students:
        grade = input("Enter new grade: ")
        students[name] = grade
        print("Grade updated successfully!")

    else:
        print("Student not found!")

elif choice == 3:

    print("\nAll Student Grades:")

    for name, grade in students.items():
        print(name, ":", grade)

else:
    print("Invalid choice!")
