
class Record:
    def __init__(self, record_id, name):
        self.record_id = record_id
        self.name = name

    def to_dict(self):
        return {
            "id": self.record_id,
            "name": self.name
        }


class Student(Record):
    def __init__(self, record_id, name, age, courses=None):
        super().__init__(record_id, name)
        self.age = age
        self.courses = courses or []

    def enroll(self, course_name):
        if course_name not in self.courses:
            self.courses.append(course_name)

    def to_dict(self):
        data = super().to_dict()
        data["age"] = self.age
        data["courses"] = self.courses
        return data


class Course(Record):
    def __init__(self, record_id, name, students=None):
        super().__init__(record_id, name)
        self.students = students or []

    def add_student(self, student_id):
        if student_id not in self.students:
            self.students.append(student_id)

    def to_dict(self):
        data = super().to_dict()
        data["students"] = self.students
        return data
