# Concepts: class attributes, @classmethod, @staticmethod, magic methods, two cooperating classes


class Student:
    """
    Represents a student with a name and a list of grades.

    Class Attribute:
        student_count (int): Total number of Student instances ever created.

    Instance Attributes:
        name (str): The student's name.
        grades (list of float): The student's grades. Always starts as an empty list.
            IMPORTANT: use grades=None in the signature and assign [] inside __init__.
            Never use a mutable default argument.

    Methods to implement:
        __init__(self, name, grades=None)
            Store name. If grades is None, assign a new empty list to self.grades.
            Increment Student.student_count by 1.

        add_grade(self, grade)
            Append grade to self.grades.
            Raise ValueError("Grade must be between 0 and 100") if grade < 0 or grade > 100.

        average(self)
            Return the average of all grades as a float.
            Return 0.0 if there are no grades.

        is_passing(self)
            Return True if average() >= 60, False otherwise.

        @classmethod get_count(cls)
            Return the current value of cls.student_count.

        @staticmethod letter_grade(score)
            Return a letter grade string based on the score:
                90–100 → "A"
                75–89  → "B"
                60–74  → "C"
                below 60 → "F"
            Must be callable without an instance: Student.letter_grade(85)

        __str__(self)
            Return a string in this exact format (avg rounded to 1 decimal, use actual values):
            "Student[Olena, avg=85.5, passing=True]"

        __eq__(self, other)
            Two students are equal if their averages are equal.

        __lt__(self, other)
            A student is less than another if their average is smaller.
    """

    student_count = 0

    def __init__(self, name, grades=None):
        # YOUR CODE HERE
        self.name = name
        self.grades = []
        Student.student_count += 1

    def add_grade(self, grade):
        # YOUR CODE HERE
        if grade < 0 or grade > 100:
            raise ValueError("Grade must be between 0 and 100")
        self.grades.append(grade)

    def average(self):
        # YOUR CODE HERE
        if len(self.grades) == 0:
            return 0.0
        else:
            return sum(self.grades)/len(self.grades)

    def is_passing(self):
        # YOUR CODE HERE
        if self.average() >= 60:
            return True
        else:
            return False

    @classmethod
    def get_count(cls):
        # YOUR CODE HERE
        return cls.student_count

    @staticmethod
    def letter_grade(score):
        # YOUR CODE HERE
        if score > 89 and score < 101:
            return "A"
        elif score > 74 and score < 90:
            return "B"
        elif score > 60 and score < 74:
            return "C"
        elif score > 0 and score < 61:
            return "F"

    def __str__(self):
        # YOUR CODE HERE
        result = round(self.average(), 1)
        return f"Student[{self.name}, avg={self.average()}, passing={self.is_passing()}]"

    def __eq__(self, other):
        # YOUR CODE HERE
        if not isinstance(other, Student):
            return False
        return self.average() == other.average()

    def __lt__(self, other):
        # YOUR CODE HERE
        if not isinstance(self, Student):
            return False
        return self.average() < other.average()


class StudentRegistry:
    """
    A registry that holds a collection of Student objects.

    Instance Attributes:
        students (list): The list of Student objects in this registry.

    Methods to implement:
        __init__(self)
            Initialize self.students as an empty list.

        add_student(self, student)
            Append the given Student object to self.students.

        get_top_student(self)
            Return the Student with the highest average.
            Return None if the registry is empty.

        get_passing_students(self)
            Return a list of all students where is_passing() is True.

        get_sorted_students(self)
            Return a new list of students sorted from highest to lowest average.

        __len__(self)
            Return the number of students in the registry.

        @classmethod from_names(cls, names)
            Alternative constructor. Takes a list of name strings.
            Creates a new StudentRegistry and adds one Student per name (no grades).
            Returns the new registry.
            Example: StudentRegistry.from_names(["Alice", "Bob"])
    """

    def __init__(self):
        # YOUR CODE HERE
        self.students = []

    def add_student(self, student):
        # YOUR CODE HERE
        self.students.append(student)

    def get_top_student(self):
        # YOUR CODE HERE
        tmp_obj = None
        highest_val = 0
        for student in self.students:
            if student.average() > highest_val:
                highest_val = student.average()
                tmp_obj = student
        return tmp_obj

    def get_passing_students(self):
        # YOUR CODE HERE
        list_of_students_who_passed = []
        for student in self.students:
            if student.is_passing() == True:
                list_of_students_who_passed.append(student)
        return list_of_students_who_passed

    def get_sorted_students(self):
        # YOUR CODE HERE
        for i in range(len(self.students)):
            for j in range(len(self.students) - 1):
                if self.students[j].average() < self.students[j+1].average():
                    self.students[j], self.students[j + 1] = self.students[j + 1], self.students[j]

        return self.students

    def __len__(self):
        # YOUR CODE HERE
        return len(self.students)

    @classmethod
    def from_names(cls, names):
        # YOUR CODE HERE
        new_registry = cls()
        for name in names:
            a = Student(name)
            new_registry.add_student(a)
            
        return new_registry