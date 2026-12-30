def get_number(msg):
	while True:
		try:
			return int(input(msg))
		except ValueError :
			print("Glt h")
def check (a,b):
	if a==b:
		print(" brabr  h")
	elif a>b:
		print("phla bda ")
	else:
		print("dosra bda h")
n1=get_number("Enter a number:")
n2=get_number("Enter dosra number:")
check(n1,n2)