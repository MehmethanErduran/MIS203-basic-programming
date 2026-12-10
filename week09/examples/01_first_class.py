"""Week 9 example 1: a class is a blueprint, an object is one thing made from it."""


class Student:
    def __init__(self, name, student_id):   # runs automatically when an object is created
        self.name = name                     # attribute: data stored inside the object
        self.student_id = student_id


ali = Student("Ali Yilmaz", "2504109001")    # create an object (an "instance")
ayse = Student("Ayse Demir", "2504109002")   # same class, different data

print(ali.name, ali.student_id)
print(ayse.name, ayse.student_id)

ali.name = "Ali Can Yilmaz"                  # attributes can be changed
print(ali.name)
print(type(ali))                             # <class '__main__.Student'>
