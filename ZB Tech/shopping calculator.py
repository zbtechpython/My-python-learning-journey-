import sys
def total_price(price,quntity):
	return price*quntity
print("----Wellcome to shoping Calculater----")
def calculate(total):
	if total>=5000:
		discount=total*10/100
		total -=discount
		print("discounted")
		print(total)
		return total
	else:
		print("you don't discount")
		return total
try:
	price=int(input("Enter you price:"))
except ValueError:
	print("Enter a number only you choosed")
	sys.exit()
try:
	quntity=int(input("Enter the product quntity:"))
except ValueError:
	print("enter number only you choosed")
	sys.exit()
total=total_price(price,quntity)
calculate(total)
	