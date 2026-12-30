class Person:
	def __init__(self, name, age):
		self.name = name
		self.age = age

class Student(Person):
	def __init__(self, name, age, roll_no, obtained_marks, total_marks):
		super().__init__(name, age)
		self.roll_no = roll_no
		self.total_marks = total_marks
		self.obtained_marks = obtained_marks
	def __str__(self):
		return f"Name:{self.name} - Roll_no:{self.roll_no} - Marks:{self.obtained_marks} - Age:{self.age}"
	@property
	def percentage(self):
		return self.obtained_marks / self.total_marks * 100

class Teacher(Person):
	def __init__(self, name, age, subject):
		super().__init__(name, age)
		self.subject = subject
	def __str__(self):
		return f"Name:{self.name} - Age:{self.age} - Subject:{self.subject}"

a = Student("ZB", 18, 267121, 500, 500)
print(a)
print(f"{a.percentage}%")
b = Teacher("Rabia", 35, "Computer Networks")
print(b)
