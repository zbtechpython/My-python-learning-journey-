class BankAccount:
    def __init__(self, name, balance=0):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Paisa 0 se zyada hona chahiye!")
            return
        self.balance += amount
        print(f"{amount} jama ho gaya. Naya balance: {self.balance}")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Paisa kam hai! Withdraw nahi ho sakta.")
            return
        self.balance -= amount
        print(f"{amount} nikal gaya. Bacha hua: {self.balance}")

    def check_balance(self):
        print(f"{self.name} ka balance hai: {self.balance}")
    def transfer(self,other,amount):
    	if self.balance<amount:
    		print("No")
    		return 
    	elif other is self:
    		print(" khud ko transfer nai ho skty")
    		return
    	else:
    		self.balance-=amount
    		other.balance+=amount
    		print(" done" )
   
# Ab isko chalao
Zain=BankAccount("Zain",2000)
Ali= BankAccount("Ali", 1000)
Zain.deposit(500)
Zain.withdraw(2000)  # Ye fail hona chahiye
Zain.withdraw(300)
Zain.check_balance()
Zain.transfer( Ali,100)
Ali.check_balance()
