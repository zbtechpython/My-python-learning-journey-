# ZB PASSWORD SAVER
import json
from typewriter import Typewriter as tm
#----------------------variables-----------------------
#Menu
tw("\t1.Save password\n\t2.see passwords")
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
		# us me wo likh Jo variabkes me input liya tha
		with open("passwords.json", "w") as f:
			json.dump(passwords, f)

		print("Password save ho gaya!")
		with open("passwords.json","r") as f:
			data=json.load(f)
			for i in data:
				print(f"{i}={data[i]}")
		