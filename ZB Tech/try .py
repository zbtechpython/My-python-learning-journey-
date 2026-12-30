while True:
	p=""
	try:
		int(input("Enter a number:"))
	except ValueError:
		p="Please enter a number"
		print(p)
	else:
		print("yaho aap ny number hi enter kiya h")
	finally:
		if p=="Please enter a number":
			print("yar tum ny number enter nai kiya so sad my ny check Kiya h")
			continue
		else:
			print("wa ji wa tm ny to schi me hi number enter kiya h my ny confirm Kiya h")
			break