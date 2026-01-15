# Student Information & Grade Evaluator

def calculate_grade(avg):
    """Determine grade based on average marks."""
    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 50:
        return "D"
    else:
        return "F"

students = {}  # Dictionary to store student data

while True:
    print("\n--- Enter Student Information ---")
    name = input("Enter student's name: ")

    marks = []
    for i in range(1, 4):
        while True:
            try:
                mark = float(input(f"Enter mark for subject {i}: "))
                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("❌ Please enter a mark between 0 and 100.")
            except ValueError:
                print("❌ Invalid input! Please enter a number.")

    avg = sum(marks) / len(marks)
    grade = calculate_grade(avg)

    # Store data in dictionary
    students[name] = {
        "Marks": marks,
        "Average": round(avg, 2),
        "Grade": grade
    }

    # Display student result
    print(f"\n✅ {name}'s Results:")
    print(f"Marks: {marks}")
    print(f"Average: {avg:.2f}")
    print(f"Grade: {grade}")

    # Check if teacher wants to continue
    cont = input("\nDo you want to enter another student? (y/n): ").lower()
    if cont != 'y':
        break

# Display all students' information
print("\n=== All Students' Data ===")
for student, data in students.items():
    print(f"\nName: {student}")
    print(f"Marks: {data['Marks']}")
    print(f"Average: {data['Average']}")
    print(f"Grade: {data['Grade']}")

print("\n🎓 Data entry complete. Thank you!")
