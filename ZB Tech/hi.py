from typewriter import Typewriter as tw
tw("welcome to ZB World\n",0.010)
def hobbies(python):
	tw(python,0.05)
def intro(name,city,country,dream):
	tw(name, 0.05)
	tw(city, 0.05)
	tw(country, 0.05)
	tw(dream, 0.05)
def menu(one,tow,three):
	tw(one,0.005)
	tw(tow,0.05)
	tw(three,0)
if __name__=="__main__":
	try:
		menu("1.My intro\n","2.Hobbies\n","3.Exit")
		while True:
			tw("\nEnter your choice:",0.05)
			a=input().strip()
			if a =="1":
				intro("My name is zain Ul Abidin\n","My city is chiniot\n","My country is Pakistan\n","My dream is full stack Developer")
				break
			elif a=="2":
				hobbies("Mujy python seekhny ka bht Shok h me maximum time whi krta rhta ho bs yhi h Meri hobbies")
				break
			elif a=="3":
				tw("bye bye you press 3 mena exit",0.005)
				exit()
			elif a=="":
				print("your press nothing")
				continue 
			else:
				print("wrong input")
				continue
	except EOFError:
		print("\nyour pree Ctrl+d")
	except KeyboardInterrupt:
		print("tm ny Ctrl+C press Kiya h")
		
