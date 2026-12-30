y=["1", "2", "3", "4", "5", "6", "7", "8","9"]
q=["1", "2", "3", "4", "5", "6", "7", "8","9"]
def k ():
	print("x Wala winner ")
	print("o Wala looser")
def j ():
	print("o Wala Jeet Mr gya h yarr😩")
	print("y Wala ka Kam tmam")
def a ():
	print(y[0]+"|" +y[1]+"|"+y[2])
	print(y[3]+"|" +y[4]+"|"+y[5])
	print(y[6]+"|" +y[7]+"|"+y[8])
a()
for i in range(5):
	c=""
	b=input("Enter your board place your icon is x:").strip()
	if b not in q:
		print("invalid board place")
		i=i-1
	else:
		b=int(b)-1
		if y[b]!= "o":
			y[b]="x"
			a()
			if "x" ==y[6] and "x" == y[7] and "x" == y[8]:
				a()
				k()
				break 
			elif "x" ==y[3] and "x" == y[4] and "x" == y[5]:
				a()
				k()
				break
			elif "x" ==y[0] and "x" == y[1] and "x" == y[2]:
				a()
				k()
				break
			elif "x" ==y[0] and "x" == y[3] and "x" == y[6]:
				a()
				k()
				break 
			elif "x" ==y[1] and "x" == y[4] and "x" == y[7]:
				a()
				k()
				break 
			elif "x" ==y[2] and "x" == y[5] and "x" == y[8]:
				a()
				k()
				break 
			elif "x"==y[0] and "x"==y[4] and "x" ==y[8]:
				a()
				k()
				break
			elif "x"==y[2] and "x"==y[4] and "x" ==y[6]:
				a()
				k()
				break
			elif y[b]=="o":
				print("ye jgh o ly cuka h")
				i=i-1
			c=input("Enert you board place your icon is o:").strip()
			if c not in q:
					print("invalid input")
					i=i-1
			else:
				c=int(c)-1
				if y[c]!="x":
					y[c]="o"
					a()
					if "o" ==y[6] and "o" == y[7] and "o" == y[8]:
							a()
							j()
							break 
					elif "o" ==y[3] and "o" == y[4] and "o" == y[5]:
							a()
							j()
							break
					elif "o" ==y[0] and "o" == y[1] and "o" == y[2]:
							a()
							j()
							break
					elif "o" ==y[0] and "o" == y[3] and "o" == y[6]:
							a()
							j()
							break 
					elif "o" ==y[1] and "o" == y[4] and "o" == y[7]:
							a()
							j()
							break 
					elif "o" ==y[2] and "o" == y[5] and "o" == y[8]:
							a()
							j()
							break 
					elif "o"==y[0] and "o"==y[4] and "o" ==y[8]:
							a()
							j()
							break
					elif "o"==y[2] and "o"==y[4] and "o" ==y[6]:
							a()
							j()
							break
				else:
						print("ye jga x Wala ly chuka h")
						i=i-1
			
			
	
			