
from models import Student, Course

s = Student(1, "Anitha", 20)
c = Course(1, "Python")

s.enroll(c.name)
c.add_student(s.record_id)

print(s.to_dict())
print(c.to_dict())
