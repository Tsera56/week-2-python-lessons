grades = []

while True:
    print("\n--- STUDENT GRADE TRACKER ---")
    print("1. Add Grade")
    print("2. View Grades")
    print("3. Calculate Average")
    print("4. Exit")

    option = input("Choose option: ")

    if option == "1":
        grade = float(input("Enter grade: "))
        grades.append(grade)
        print("Grade added!")

    elif option == "2":
        print("Grades:", grades)

    elif option == "3":
        if grades:
            average = sum(grades) / len(grades)
            print(f"Average Grade: {average:.2f}")
        else:
            print("No grades recorded yet.")

    elif option == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")