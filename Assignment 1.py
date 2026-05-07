# Student Record Management System (SRMS)

# Function to calculate grade
def calculate_grade(avg):
    if avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 50:
        return "D"
    else:
        return "F"

# Function to process student data
def process_student():
    name = input("Enter student name: ")
    student_id = input("Enter student ID: ")

    print("Enter scores for 3 subjects:")
    s1 = float(input("Subject 1: "))
    s2 = float(input("Subject 2: "))
    s3 = float(input("Subject 3: "))

    total = s1 + s2 + s3
    average = total / 3
    grade = calculate_grade(average)

    print("\n--- STUDENT RESULT ---")
    print("Name:", name)
    print("ID:", student_id)
    print("Total:", total)
    print("Average:", average)
    print("Grade:", grade)
    print("----------------------\n")

# Main program loop
def main():
    while True:
        process_student()

        choice = input("Do you want to enter another student? (yes/no): ")
        if choice.lower() != "yes":
            print("Exiting system...")
            break

# Run program
main()