def calculate_percentage(days_present, total_days):
    percentage = (days_present / total_days) * 100
    return percentage


def attendance_status(percentage):
    if percentage >= 75:
        return "Regular"
    elif percentage >= 50:
        return "Average"
    else:
        return "Irregular"


def display_record(student):
    print("\n==============================")
    print("      ATTENDANCE RECORD")
    print("==============================")

    print(f"Student Name        : {student['name']}")
    print(f"Student ID          : {student['id']}")
    print(f"Course              : {student['course']}")
    print(f"Total School Days   : {student['total_days']}")
    print(f"Days Present        : {student['present']}")
    print(f"Days Absent         : {student['absent']}")
    print(f"Attendance %        : {student['percentage']:.2f}%")
    print(f"Attendance Status   : {student['status']}")

    print("==============================\n")


students = []

print("==============================")
print("   ATTENDANCE TRACKING SYSTEM")
print("==============================")

while True:

    name = input("Enter student name: ")
    student_id = input("Enter student ID: ")
    course = input("Enter course: ")

    total_days = int(input("Enter total school days: "))
    present = int(input("Enter days present: "))

    absent = total_days - present

    percentage = calculate_percentage(present, total_days)

    status = attendance_status(percentage)

    student = {
        "name": name,
        "id": student_id,
        "course": course,
        "total_days": total_days,
        "present": present,
        "absent": absent,
        "percentage": percentage,
        "status": status
    }

    students.append(student)

    display_record(student)

    choice = input("Do you want to add another student? (yes/no): ")

    if choice.lower() != "yes":
        break

print("\nProgram Ended.")