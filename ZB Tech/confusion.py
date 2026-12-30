with open("z.py","w") as f:
	f.write('with open("z.py","w") as f:\n	print("[program finished]")')
with open("z.py","r") as f:
	code=f.read()
	exec(code)
	