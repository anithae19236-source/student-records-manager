
from models import Student, Course
from storage import save_data, load_data

students = [Student(1, "Anitha", 20)]
courses = [Course(1, "Python")]

students[0].enroll("Python")
courses[0].add_student(1)

save_data(students, courses)

loaded_students, loaded_courses = load_data()

print(loaded_students[0].name)
print(loaded_courses[0].name)
