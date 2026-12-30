#Bank system 
import getpass
amount=1500
pin="1234"
Name="Ali"
h=[]
while True:
	login=False
	o=4
	s=0
	a=input("Enter your Name:")
	if a==Name:
		while s<3:
			o-=1
			k=getpass.getpass(f"Enter your pin code you have only 3 tries and {o} is the pending:")
			s+=1
			if k==pin:
				login=True
				break
		if login==True:
			print("1.Check balnce")
			print("2.withdraw Cash")
			print("3.Add payment")
			print("4.change pin")
			print("5.See transsextion history")
			n=input("Enter your choice:")
			if n=="1":
				print("print your amount is",amount)
			elif n=="2":
				q=input("Enter cash that your withdrawal:")
				if q.isdigit():
						q=int(q)
						if q==0:
							print("O nai ho skty withdrawal")
						else:
							if q>amount:
								print("g ap aoukat sy zyda enter kr rhy ho")
							else:
								amount -=q
								h.append(f"{q} Cash withdrawal kraya gya")
								print(f"{q} is now withradwl your current amount is",amount)
				else:
					print("your payment style is wrong")
			elif n=="3":
					e=input("Enter payment that you add:")
					if e.isdigit():
							e=int(e)
							if e==0:
								print("0 nai ho skty add")
							else:
								amount +=e
								h.append(f"{e} ---date ko add kiye")
								print(f"{e} are added in your account now your current amount is {amount}")
					else:
						print("your payment method is wrong")
			elif n=="4":
				w=input("Enter you current pin:")
				if w==pin:
					r=input("Enter you new pin:")
					pin=r
					print("your pin is updated")
				else:
					print("your cureent pin is worng")
			elif n=="5":
				if h ==[]:
					print("No trasnsctation history yet")
				else:
					for z in h:
						print(z)
			else:
				print("your choice is wrong")
		else:
			print("your account is rejected for temprorly")
			break
	else:
		print("your name is not register")