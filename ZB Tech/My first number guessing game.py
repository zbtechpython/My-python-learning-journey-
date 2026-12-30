import random 
a=random.randint(0,10)
while True:
	for i in range(3):
			b=int(input("guess kro yar jldi mujy phly bht gussa Aa rha h 😏🤬:"))
			if a > b:
				print("aby thoda bda soch bhdwy Kai k")
			elif a<b:
				print("aby ab thoda chota soch kmeeny insan")
			else:
				print("aby bhdwy to Jeet gya h ab HS ly😁" )
				a=random.randint(0,10)
				break
				
	else:
		print("to many attempts")
		a=random.randint(0,10)
		
	