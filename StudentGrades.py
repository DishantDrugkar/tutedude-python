# Student Grades Management
students = {"Alice": "A", "Bob": "B"}  # Example dictionary

while True:
    print("\nOptions:\n1. Add Student\n2. Update Grade\n3. Print Grades\n4. Exit")
    choice = input("Choose an option: ")

    if choice == "1":
        name = input("Enter student name: ")
        grade = input("Enter grade: ")
        students[name] = grade
        print(f"{name} added with grade {grade}.")
    elif choice == "2":
        name = input("Enter student name to update: ")
        if name in students:
            grade = input("Enter new grade: ")
            students[name] = grade
            print(f"{name}'s grade updated to {grade}.")
        else:
            print(f"{name} not found.")
    elif choice == "3":
        print("\nAll Student Grades:")
        for student, grade in students.items():
            print(f"{student}: {grade}")
    elif choice == "4":
        break
    else:
        print("Invalid option!")