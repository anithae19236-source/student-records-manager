
from models import Student, Course
from storage import save_data, load_data



def get_number(prompt):
    while True:
        try:
            number = int(input(prompt))
            if number <= 0:
                print("Please enter a positive number")
                continue
            return number
        except ValueError:
            print("Numbers only, try again")



def next_id(items):
    biggest = 0

    for item in items:
        if item.record_id > biggest:
            biggest = item.record_id

    return biggest + 1



def find_by_id(items, record_id):
    for item in items:
        if item.record_id == record_id:
            return item

    return None



def add_student(students):
    name = input("Name: ").strip()

    if name == "":
        print("Name cannot be empty")
        return

    age = get_number("Age: ")

    students.append(
        Student(next_id(students), name, age)
    )

    print("Student added successfully")



def list_students(students):
    if len(students) == 0:
        print("No students yet")
        return

    print("\n--- STUDENT LIST ---")

    for s in students:
        print(
            f"ID: {s.record_id}, Name: {s.name}, "
            f"Age: {s.age}, Courses: {s.courses}"
        )



def search_students(students):
    text = input("Search name: ").strip().lower()

    if text == "":
        print("Please enter a name to search")
        return

    found = False

    for s in students:
        if text in s.name.lower():
            print(f"ID: {s.record_id}, Name: {s.name}")
            found = True

    if not found:
        print("No match found")



def update_student(students):
    student_id = get_number("Student ID: ")
    student = find_by_id(students, student_id)

    if student is None:
        print("No such student")
        return

    new_name = input("New name: ").strip()

    if new_name == "":
        print("Name cannot be empty")
        return

    student.name = new_name
    student.age = get_number("New age: ")

    print("Student updated successfully")



def delete_student(students, courses):
    student_id = get_number("Student ID: ")
    student = find_by_id(students, student_id)

    if student is None:
        print("No such student")
        return

    students.remove(student)

    for c in courses:
        if student.record_id in c.students:
            c.students.remove(student.record_id)

    print("Student deleted successfully")



def add_course(courses):
    name = input("Course name: ").strip()

    if name == "":
        print("Course name cannot be empty")
        return

    courses.append(
        Course(next_id(courses), name)
    )

    print("Course added successfully")



def enroll_student(students, courses):
    student_id = get_number("Student ID: ")
    course_id = get_number("Course ID: ")

    student = find_by_id(students, student_id)
    course = find_by_id(courses, course_id)

    if student is None or course is None:
        print("Student or course not found")
        return

    if course.name in student.courses:
        print("Student is already enrolled in this course")
        return

    student.enroll(course.name)
    course.add_student(student.record_id)

    print("Student enrolled successfully")



def list_courses(courses):
    if len(courses) == 0:
        print("No courses yet")
        return

    print("\n--- COURSE LIST ---")

    for c in courses:
        print(
            f"ID: {c.record_id}, Name: {c.name}, "
            f"Students: {c.students}"
        )


# 12. Main Menu
def main():
    students, courses = load_data()

    while True:
        print("\n===== STUDENT RECORDS MANAGER =====")
        print("1. Add Student")
        print("2. List Students")
        print("3. Search Students")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Add Course")
        print("7. Enroll Student")
        print("8. List Courses")
        print("0. Exit")

        choice = input("Choose: ").strip()

        try:
            if choice == "1":
                add_student(students)

            elif choice == "2":
                list_students(students)

            elif choice == "3":
                search_students(students)

            elif choice == "4":
                update_student(students)

            elif choice == "5":
                delete_student(students, courses)

            elif choice == "6":
                add_course(courses)

            elif choice == "7":
                enroll_student(students, courses)

            elif choice == "8":
                list_courses(courses)

            elif choice == "0":
                save_data(students, courses)
                print("Thank you!")
                break

            else:
                print("Choose a number from 0 to 8")
                continue

            save_data(students, courses)

        except (ValueError, KeyError, TypeError) as error:
            print("Something went wrong:", error)


if __name__ == "__main__":
    main()
