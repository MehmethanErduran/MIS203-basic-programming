"""Week 9 example 2: methods are functions that belong to a class and use self."""


class Student:
    def __init__(self, name, grades):
        self.name = name
        self.grades = grades

    def add_grade(self, grade):          # a method that changes the object
        self.grades.append(grade)

    def average(self):                   # a method that returns a value
        if not self.grades:
            return 0.0
        return sum(self.grades) / len(self.grades)

    def passed(self):                    # a method can call another method with self
        return self.average() >= 60


ali = Student("Ali", [80, 90, 70])
ayse = Student("Ayse", [45, 50])

ayse.add_grade(85)

print(f"{ali.name}: {ali.average():.2f} passed={ali.passed()}")
print(f"{ayse.name}: {ayse.average():.2f} passed={ayse.passed()}")
