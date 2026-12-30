from time import time 
name = input("Enter your name: ")

start = time( )
letters = "abcdefghijklmnopqrstuvwxyz"
upper = " ABCDEFGHIGKLMNOPQRSTUVWXYZ"
number = "1234567890"
special = "@$&!=^/¥€¢£§()"
chars = letters + number + special + upper

guess = [ ]
for val in range(12):
      a=[i for i in chars]
      for y in range(val):
      	a = [x + i for i in chars for x in a]
      guess = guess + a
      if name in guess:
      	break
      	
print(f"{name = } : {len(guess)} guesses")
print(f" runtime: {str(time() - start)}" )

