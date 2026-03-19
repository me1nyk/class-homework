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
        self.name = name
        self.grades = grades if grades is not None else []
        Student.student_count += 1
        # YOUR CODE HERE


    def add_grade(self, grade):
        if grade < 0 or grade > 100:
            raise ValueError("Grade must be between 0 and 100")
        self.grades.append(grade)
        # YOUR CODE HERE


    def average(self):
        if not self.grades:
            return 0.0
        return sum(self.grades) / len(self.grades)

        # YOUR CODE HERE
        pass

    def is_passing(self):
        return self.average() >= 60


    @classmethod
    def get_count(cls):
        return cls.student_count

    @staticmethod
    def letter_grade(score):
        if 90 <= score <= 100:
            return "A"
        elif 75 <= score <= 89:
            return "B"
        elif 60 <= score <= 74:
            return "C"
        else:
            return "F"

        # YOUR CODE HERE
        pass

    def __str__(self):
        avg = round(self.average(), 1)
        passing = self.is_passing()
        return f"Student[{self.name}, avg={avg}, passing={passing}]"
        # YOUR CODE HERE
        pass

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average() == other.average()
        # YOUR CODE HERE
        pass

    def __lt__(self, other):
        if not(isinstance(other, Student)):
            return NotImplemented
        return self.average() < other.average()
        # YOUR CODE HERE
        pass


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

    def __init__(self, students=None):
        self.students = students if students else []
        # YOUR CODE HERE


    def add_student(self, student):
        self.students.append(student)
        # YOUR CODE HERE


    def get_top_student(self):
        if not self.students:
            return None
        return max(self.students, key=lambda s: s.average())

        # YOUR CODE HERE
        pass

    def get_passing_students(self):
        return [s for s in self.students if s.average() >= 60]
        # YOUR CODE HERE
        pass

    def get_sorted_students(self):
        return sorted(self.students, key=lambda s: s.average(), reverse=True)
        # YOUR CODE HERE
        pass

    def __len__(self):
        return len(self.students)
        # YOUR CODE HERE
        pass

    @classmethod
    def from_names(cls, names):
        registry = cls()
        for name in names:
            student = Student(name)
            registry.add_student(student)
        return registry
        # YOUR CODE HERE
        pass
