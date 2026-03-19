class Student:
    student_count = 0

    def __init__(self, name, grades=None):
        self.name = name
        if grades is None:
            self.grades = []
        else:
            self.grades = list(grades)

        Student.student_count += 1

    def add_grade(self, grade):
        if grade < 0 or grade > 100:
            raise ValueError("Grade must be between 0 and 100")
        self.grades.append(float(grade))

    def average(self):
        if not self.grades:
            return 0.0
        return sum(self.grades) / len(self.grades)

    def is_passing(self):
        return self.average() >= 60

    @classmethod
    def get_count(cls):
        return cls.student_count

    @staticmethod
    def letter_grade(score):
        if score >= 90:
            return "A"
        elif score >= 75:
            return "B"
        elif score >= 60:
            return "C"
        else:
            return "F"

    def __str__(self):
        avg = round(self.average(), 1)
        return f"Student[{self.name}, avg={avg}, passing={self.is_passing()}]"

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average() == other.average()

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average() < other.average()


class StudentRegistry:

    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def get_top_student(self):
        if not self.students:
            return None
        return max(self.students)

    def get_passing_students(self):
        return [s for s in self.students if s.is_passing()]

    def get_sorted_students(self):
        return sorted(self.students, reverse=True)

    def __len__(self):
        return len(self.students)

    @classmethod
    def from_names(cls, names):
        registry = cls()
        for name in names:
            registry.add_student(Student(name))
        return registry