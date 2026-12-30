import random
while True:
	s=("abcdefghijklmnopqrstuvwxyz0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ@#$_&?")
	w=""
	j=input("enter password length:")
	if j.isdigit()==True:
		j=int(j)
		for i in range(j):
				b=random.choice(s)
				w=w+b
		print(w)
	else:
		print("invalid input only enter you password limit not over pngy bazi smj aai ky nai Hun number enter kri agli wari program mor chla k")