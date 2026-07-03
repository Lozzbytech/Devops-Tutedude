student_grades = {
    "Alice": 85,
    "Bob": 92,
    "Charlie": 78
}

while True:
    print("\n---Student records ---")
    print("Options: 1 (Add student), 2 (Update), 3 (print All), 4 (Exit)")
    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        name = input("enter new student name: ")
        grade = input(f"enter grade for {name}: ")
        student_grades[name] = grade
        print(f"Added {name}!")

    elif choice == "2":
        name = input("enter student name to update: ")
        if name in student_grades:
            new_grade = input(f"enter new grade for {name}: ")
            student_grades[name] = new_grade
            print(f"Updated {name}'s grade to {new_grade}!")
        else:
            print("student not found")
    
    elif choice == "3":
        print("\n---Student Records---")
        for name, grade in student_grades.items():
            print(f"{name}: {grade}")

    elif choice == "4":
        print("Exiting...")
        break
    else:
        print("invalid choice")