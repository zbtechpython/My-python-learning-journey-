import random
c=["rock","paper","scissors"]
b=random.choice(c)
while True:
	a=input("Enter you choice:").lower()
	if a!="rock" and a!="paper" and a!="scissors":
		print("invalid input")
	else:
		print("your choice",a)
		print("computer choice",b)
		if a==b:
			print("draw")
		elif b=="rock"and a=="scissors":
			print(" conputer winner")
		elif b=="scissors"and a=="paper" :
			print("computer winner" )
		elif b=="paper" and a=="rock":
			print("Computer winner")
		else:
			print("you win")
			
	


