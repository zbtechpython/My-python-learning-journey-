def auto():
	total=0
	with open("Z.txt","a") as f:
		for i in M.lis:
			total+=i.price
			f.write(f"App={i.app_name} \n App price={i.price}\n")
	f=open("Z.txt","r")
	data =f.read()
	print(data)
	print(f"apka total cash {total} ropy h")
class M:
	lis=[ ]
	def __init__(self,app_name,price):
		self.app_name=app_name
		self.price=price
		M.lis.append(self)
p=M("zulqrnain",1200)
p1=M("ZB Studio",100)
p2=M("Meta AI",100)
p3=M("ZB Bank limited",389)
auto()



