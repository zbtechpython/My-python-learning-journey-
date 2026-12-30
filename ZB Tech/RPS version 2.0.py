import random
b=["rock","paper","scissors"]
r=0
x=1
while x==1:
	j=random.choice(b)
	def y ():
		s=input("do you want to continue this game if no press 0 but if not than press 1:")
		if s =="0":
			print("Now your are out of game")
			global x
			x=2
		elif s=="1":
			x=1
			print("you can continue your game...")
		else:
			print("invalid input")	
	def z ():
		global r
		if w==True:
			r=r+1
			print("your scor is now because your are winner wo abi h",r)
		else:
			print("your scor is not increase because your loser wo abi h",r)
	o=input("enter you choice:").lower()
	if o not in b:
		print("your choice is invalid")
		y()
	else:
		if o==j:
			print("Draw")
			y()
		elif o=="rock" and j=="scissors":
			w=True
			z()
			print(j)
			y()
		elif o=="scissors" and j=="paper":
			w=True
			z()
			print(j)
			y()
		elif o=="paper" and j=="rock":
			w=True
			z()
			print(j)
			y()
		else:
			print(j)
			w=False
			z()
			y()