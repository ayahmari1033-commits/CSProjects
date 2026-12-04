import csv

GRADE_BOUNDARIES = (90.0, 80.0, 70.0, 60.0)
GRADE_LETTERS = ('A','B','C','D','F')

student_grades = {1001: [88.5, 92.0, 79.0, 95.5, 82.0],
                1002: [90.0, 78.5, 64.0, 74.0, 94.0],
                1003: [15.0, 80.5, 93.0, 26.0, 87.5],
                1004: [90.0, 72.5, 69.5, 74.0, 73.0],
                1005: [78.0, 31.5, 87.0, 11.0, 55.0]}

enrolled_courses = set({"CS101", "MATH201", "ENG102"})

class Student:
    def __init__(self, student_id, name, courses, scores):
        self.student_id = student_id
        self.name = name
        self.courses = courses
        self.scores = scores

    def calculate_average(self):
        avg = sum(self.scores) / len(self.scores)
        return avg

    def calculate_gpa(self):
        gpa = 0
        avg = self.calculate_average()
        if avg >= 90:
            gpa = 4.0
        elif 89.9 >= avg >= 80.0:
            gpa = 3.0
        elif 79.9 >= avg >= 70.0:
            gpa = 2.0
        elif 69.9 >= avg >= 60:
            gpa = 1.0
        else:
            gpa = 0

        return gpa



    def get_standing(self):
        gpa = self.calculate_gpa()
        if gpa >= 3.5:
            return "Dean's List"
        elif gpa >= 2.0:
            return "Good Standing"
        else:
            return "Probation Risk"

    def get_grade_letter(self):
        avg = self.calculate_average()

        letter_grade = GRADE_LETTERS[-1]
        for i, boundary in enumerate(GRADE_BOUNDARIES):
            if avg >= boundary:
                letter_grade = GRADE_LETTERS[i]
                break
        return letter_grade

    def display_summary(self):
        print(f"{self.student_id} {self.name} {self.calculate_average():.2f} {self.calculate_gpa()} {self.get_standing()}")

class HonorsStudent(Student):
    def __init__(self, student_id, name, courses, scores, honors_program):
        Student.__init__(self, student_id, name, courses, scores)
        self.honors_program = honors_program
        

    def display_summary(self):
        print(f"{self.student_id} {self.name} {self.calculate_average():.2f} {self.calculate_gpa()} {self.get_standing()}")



students = [Student(1001, "Alex Mercer", "CS101", student_grades[1001]),
 Student(1002, "Jordan Lee", "MATH201", student_grades[1002]),
 Student(1003, "Taylor Swift", "ENG102", student_grades[1003]),
 HonorsStudent(1004, "Morgan Reed", "CS101", student_grades[1004], "Honors program 1"),
 HonorsStudent(1005, "Sam Parker", "MATH201", student_grades[1005], "Honors program 2")]

def display_menu():
    print("============================================================")
    print("ACADEMIC PERFORMANCE TRACKING SYSTEM")
    print("============================================================")
    print("1. Add Student Record")
    print("2. Compute GPA Report")
    print("3. Display Sorted Student Roster")
    print("4. Search Student Record")
    print("5. Class Analytics")
    print("6. Save Records")
    print("7. Load Records")
    print("0. Exit")
    print()
    print("============================================================")



def validate_student_name(name):
    """ Validates and formats a student name"""
    full_name = " ".join(name.split())
    full_name = full_name.strip().title()

    # Error handling
    if (any(char.isdigit() for char in full_name)):
        raise ValueError("[ERROR] Name may only contain letters and hyphens")
    elif not name.strip():
        raise ValueError("[ERROR] Name cannot be empty")
    elif (len(full_name.split()) <= 1):
        raise ValueError("[ERROR] Please enter both first and last name")
    return full_name

def add_student_records(students):
    """ Handles all logic for Menu Option 1
        - Validate Student ID
        - Prevent Duplicate IDs
        - Process courses/scores
        - Create Student/HonorsStudent objects
        - Add objects to student list """

    while True:
        student_id = (input("Enter 4-digit Student ID: "))

        # ID Validation
        if not (len(student_id) == 4 and student_id.isdigit()):
            print("[NOTICE] Invalid ID format. Must be a 4-digit number.")
            continue

        # Duplicate Prevention
        student_id = int(student_id) 
        if any(student.student_id == student_id for student in students):
            print(f"[ERROR] Student ID already exists. Duplicate IDs are not allowed.\n")   
            continue

        break
    
    while True:
        try:
            # Name Validation
            student_name = input("Enter Student Name: ")
            print()
            student_name = validate_student_name(student_name)
            break
        except ValueError as excpt:
            print(excpt)
            print()


    print()

    courses = input("Enter courses (space separated): ")
    course_list = [c.upper() for c in courses.split()]
    
    for i in course_list:
        if i not in enrolled_courses:
            enrolled_courses.add(i)

    # Score Validation
    isValid = False
    while not isValid:
        try:
            scores = input("Enter scores (comma separated): ")
            scores_list = [float(score) for score in scores.split(',')]
            break
        except ValueError:
            print("[ERROR] Enter a valid score")
    
    # Create and append Student/HonorsStudent objects
    student_type = int(input("Enter Student Type (1-Regular, 2-Honors) "))
    if student_type == 1:
        students.append(Student(student_id, student_name, course_list, scores_list))
    elif student_type == 2:
        honors_program = input("Enter Honors Program: ")
        students.append(HonorsStudent(student_id, student_name, course_list, scores_list, honors_program))
    
    # Success Message
    print(f"[SUCCESS] Record added for {student_name} (ID: {student_id})")    

def compute_gpa_report(students):
    """ Handles all logic for Menu Option 2 """
    print("ID Name Avg Letter GPA Standing")
    print("-"*60)
    for index, student in enumerate(students):
        print(f"{student.student_id} {student.name} {student.calculate_average():.2f} {student.get_grade_letter()} {student.calculate_gpa()} {student.get_standing()}")

def filter_students_by_status(students, target_status):
    """ Filters students and returns a list of filtered students """
    filtered_list = []
    for student in students:
        if target_status == "All Students":
            filtered_list.append(student.student_id)
        elif student.get_standing() == target_status:
            filtered_list.append(student.student_id)
    return filtered_list

def sorted_roster(students):
    """ Sort students by academic standing and ID, name, GPA, or score.
        Handles all logic for Menu Option 3 """

    academic_standing_list = ["All Students", "Dean's List", "Good Standing", "Probation Risk"]
    print("Filter Options")
    print("1. All Students")
    print("2. Dean's List")
    print("3. Good Standing")
    print("4. Probation\n")

    while True:
        try:
            filter_input = int(input(("Select filter: ")))
            if (1 <= filter_input <= 4):
                break
            else:
                print("[ERROR] Please select a number between 1 and 4")
        except ValueError:
            print("[ERROR] Invalid Filter Option")
            continue


    print("\nSort Options")
    print("1. Student ID")
    print("2. Name")
    print("3. GPA")
    print("4. Average Score\n")


    while True:
        try:
            sort_option = int(input("Select sort option: "))
            if (1 <= sort_option <= 4):
                break
            else:
                print("[ERROR] Please select a number between 1 and 4")
        except ValueError:
            print("[ERROR] Invalid Sort Option")
    
    print(f"\nID Name Average GPA Standing")
    print("="*60)

    target_stat = academic_standing_list[filter_input-1]
    target_students = filter_students_by_status(students, target_stat)


    if sort_option == 1:
        sorted_list = sorted(students, key=lambda student: student.student_id)
    elif sort_option == 2:
        sorted_list = sorted(students, key=lambda student: student.name)
    elif sort_option == 3:
        sorted_list = sorted(students, key=lambda student: student.calculate_gpa(), reverse=True)
    elif sort_option == 4:
        sorted_list = sorted(students, key=lambda student: student.calculate_average())

    for student in sorted_list:
        if student.student_id in target_students:
            student.display_summary()


def save_records_to_file(students, filename="students.csv"):
    """ Save student records into students.csv """
    """ Handles all logic for Menu Option 6 """
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Type", "ID", "Name", "Courses", "Scores", "Honors_Program"])

        for student in students:
            # Join course list and scores list
            courses = ";".join(student.courses) if isinstance(student.courses, list) else student.courses
            scores = ";".join(str(score) for score in student.scores)

            if isinstance(student, HonorsStudent):
                student_type = "Honors"
                honors_program = student.honors_program
            else:
                student_type = "Regular"
                honors_program = ""
            writer.writerow([student_type, student.student_id, student.name, courses, scores, honors_program])

    
    print(f"[SUCCESS] Records saved to {filename}")

def load_records_from_file(filename="students.csv"):
    """ Loads student records from students.csv """
    """ Handles all logic for Menu Option 7 """
    try:
        with open(filename, "r") as file:
            reader = csv.reader(file)
            header = next(reader)

            # Prevent duplicate Students
            students.clear()

            for row in reader:
                if not row:
                    continue
                student_id = int(row[1])
                student_name = row[2]
                student_courses = row[3].split(";")

                # Reconstruct objects
                student_scores = [float(score) for score in row[4].split(";")]
                if row[0] == "Honors":
                    honors_program = row[5]
                    students.append(HonorsStudent(student_id, student_name, student_courses, student_scores, honors_program))
                else:
                    students.append(Student(student_id, student_name, student_courses, student_scores))
        print(f"[SUCCESS] Loaded {len(students)} student records from {filename}")
    except FileNotFoundError:
        print(f"[ERROR] {filename} not found")

def generate_class_statistics(students):
    """ Generates system analytics """
    """ Handles all logic for Menu Option 5 """

    score_list = [score for student in students for score in student.scores]
    num_honors_students = sum(1 for student in students if isinstance(student, HonorsStudent))
    average_scores = sum(score_list) / len(score_list)

    gpa_list = [student.calculate_gpa() for student in students]
    avg_gpa = sum(gpa_list) / len(gpa_list)
    

    print(f"\nTotal Students: {len(students)}")
    print(f"Honors Students: {num_honors_students}")
    print(f"Highest Score: {max(score_list)}")
    print(f"Lowest Score: {min(score_list)}")
    print(f"Overall Average: {average_scores:.2f}")
    print(f"Average GPA: {avg_gpa:.2f}")

    print("Unique Courses: ")
    for i in enrolled_courses:
        print(i)

def search_student_record(students):
    """ Handles all logic for Menu Option 4 
        Search student by name or ID """

    search = input("Enter Student ID or Name substring: ")

    print("\n=============================")
    isValid = False

    for i in range(len(students)):
        current_name = students[i].name
        current_id = students[i].student_id

        # Check if the search matches with the current name/ID
        if (search.lower() in current_name.lower()) or (str(current_id) == search):
            isValid = True
            print(f"ID: {current_id}")
            print(f"Name: {current_name}")

            # Get student type
            if isinstance(students[i], HonorsStudent):
                student_type = "Honors Student"
            else:
                student_type = "Regular Student"

            print(f"Type: {student_type}")
            print(f"Average: {students[i].calculate_average()}")
            print(f"Letter: {students[i].get_grade_letter()}")
            print(f"GPA: {students[i].calculate_gpa()}")
            print(f"Standing: {students[i].get_standing()}")

            if student_type == "Honors Student":
                print(f"Honors Program: {students[i].honors_program}")

    # If no matches found, display error message
    if not isValid:
        print(f"[NOTICE] No records found matching '{search}'.")
    print("=============================")
         

# Main program
def main():
    system_active = True
    while system_active:
        user_input = -1
        display_menu()
        user_input = (input("Select an option (0-7): "))
        print("\n\n")

        # Choice Validation
        try:
            val = int(user_input)
            if not (0 <= val <= 7):
                print("[ERROR] Invalid choice. Select an option between 0 and 7.")
                continue
        except ValueError:
            print("[ERROR] Invalid choice. Select an option between 0 and 7.")
            continue

        user_input = int(user_input)
        if user_input == 1:
            print()
            print("--- Option 1: Add Student Record ---")
            print()
            add_student_records(students)
        elif user_input == 2:
            print()
            print("--- Option 2: GPA REPORT ---")
            print()
            compute_gpa_report(students)
        elif user_input == 3:
            sorted_roster(students)
        elif user_input == 4:
            search_student_record(students)
        elif user_input == 5:
            print()
            print("--- CLASS ANALYTICS ---")
            print()
            generate_class_statistics(students)
        elif user_input == 6:
            save_records_to_file(students)
        elif user_input == 7:
            load_records_from_file()
        elif user_input == 0:
            # Display a logout message, break the execution loop, and gracefully exit the program
            print("Logging out of Academic Management System. Goodbye!")
            system_active = False

if __name__ == "__main__":
    main()