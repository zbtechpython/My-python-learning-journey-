def report (name,age,marks):
	print("-----student report----------")
	print("Name",name)
	print("age",age)
	print("Marks",marks)
	if marks > 80:
		grade="A"
	elif marks >70 and marks <80:
		grade="B"
	elif marks > 60 and marks <70:
		grade="C"
	else:
		grade="Fali"
	print("Grade",grade)
name=input("Enter name:")
agr=input("Enter Age:")
marks=int(input("Enter you marks:"))
report(name,age,marks)