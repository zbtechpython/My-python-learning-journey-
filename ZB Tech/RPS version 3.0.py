import random
b=["rock","paper","scissors"]
u=0
r=0
x=1
def f ():
		print("Computer choice is",j)
		print("Your choice is",o)
def y ():
	global u
	while u==0:
		s=input("do you want to continue this game if no press 0 but if not than press 1:").strip()
		if s =="0":
			print("Now your are out of game")
			global x
			x=2
			u=1
		elif s=="1":
			x=1
			print("you can continue your game...")
			u=1
		else:
			print("you didn't choose 0 or 1 you choose",s)	
def z ():
	global r
	if w==True:
		r=r+1
		print("your scor is now incerease because your are winner wo abi h",r)
	else:
		print("you lose")
		print("your scor is not increase wo abi h",r)
while x==1:
	u=0
	j=random.choice(b)
	o=input("(rock-paper-scissors) choose one in these options:").lower().strip()
	if o not in b:
		print("your choice is not in options your choice is",o)
		y()
	else:
		if o==j:
			f()
			print("Draw because computer and your choice is same")
			y()
		elif o=="rock" and j=="scissors":
			w=True
			f()
			z()
			y()
		elif o=="scissors" and j=="paper":
			w=True
			f()
			z()
			y()
		elif o=="paper" and j=="rock":
			w=True
			f()
			z()
			y()
		else:
			w=False
			f()
			z()
			y()
