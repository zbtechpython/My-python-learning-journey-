# ZB PASSWORD SAVER
import json
from typewriter import Typewriter as tw
#----------------------variables-----------------------
#Menu
tw("\t1.Save password\n\t2.see passwords\n\t3.close program\n",0.05)
tw("\tdono me sy koi choose kro:",0.05)
choice=input()
if choice=="1":
	while True:
		thing = input("kis cheez ka password hai: ")
		user_name = input("Enter your user name: ")
		password = input("Enter your password: ")
		if thing == "" or user_name == "" or password == "":
			print("koi to khali hai")
			continue
		else:
		# file banai json ki
			passwords = {thing: {user_name: password}}
		# us me wo likh Jo variabkes me input liya th
		try:
			with open("passwords.json", "r") as f:
				passwords=json.load(f)
		except:
			passwords={}
		with open("passwords.json", "w") as f:
			passwords[thing]={user_name:password}
			json.dump(passwords,f)
			print("Password save ho gaya!")
			break
elif choice =="2":
	try:
		with open("passwords.json","r") as f:
			data=json.load(f)
			for i in data:
				tw(f"\t{i}={data[i]}",0.005)
	except FileNotFoundError:
		print("abi koi passwords nai h")
elif choice =="3":
	tw(" Now program is closed\n",0.07)
else:
	print("\twrong choice")
		