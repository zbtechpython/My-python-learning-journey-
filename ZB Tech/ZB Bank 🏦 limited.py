import time

# --- Database (Dictionary me data save ho raha hai) ---
users_pin = {"Ali": "1234"}          # Naam : Pin
transaction_history = {"Ali": []}    # Naam : History list
balances = {"Ali": 1000}             # Naam : Pese
lock_until = {}                      # Naam : Kab tak lock hai

print("\t|--------------------------------------|")
print("   \t\t 🏦ZB Bank Limited🏦")
print("\t|--------------------------------------|")

while True:
	print("\t1. Log in")
	print("\t2. Create new account")
	print("\t3. Stop program")
	choice = input("\tEnter your choice in given Serial number: ").strip()

	# --- 1. LOG IN ---
	if choice == "1":
		login_success = False
		attempts_left = 3
		attempt_count = 1
		username = input("\tEnter your Name:")

		# Check karo ke account lock to nahi hai
		if username in lock_until and time.time() < lock_until[username]:
			remaining = int(lock_until[username] - time.time())
			print(f"\tYour account is locked, please wait {remaining} seconds")
			continue

		if username in users_pin:
			# Pin ke liye 3 tries do
			while attempt_count < 4:
				attempts_left -= 1
				pin_input = input(f"\tEnter your pin code, you have only 3 tries and {attempts_left} is pending: ")
				attempt_count += 1
				if pin_input == users_pin[username]:
					login_success = True
					break

			# Agar login ho gaya to Bank Menu dikhao
			if login_success == True:
				while True:
					print("\t1. Check balance")
					print("\t2. Withdraw Cash")
					print("\t3. Add payment")
					print("\t4. Change pin")
					print("\t5. See transaction history")
					print("\t6. Logout")
					menu_choice = input("\tEnter your choice in given Serial number:").strip()

					if menu_choice == "1":
						print("\tYour amount is", balances[username])
					elif menu_choice == "2":
						withdraw_amount = input("\tEnter cash that you want to withdraw: ")
						if withdraw_amount.isdigit():
							withdraw_amount = int(withdraw_amount)
							if withdraw_amount == 0:
								print("\t0 cannot be withdrawn")
							else:
								if withdraw_amount > balances[username]:
									print("\tYou are entering more than your balance")
								else:
									balances[username] -= withdraw_amount
									transaction_history[username].append(f"\t{withdraw_amount} Cash withdrawal done")
									print(f"\t{withdraw_amount} is now withdrawn, your current amount is", balances[username])
						else:
							print("\tYour payment style is wrong")
					elif menu_choice == "3":
						deposit_amount = input("\tEnter payment that you want to add: ")
						if deposit_amount.isdigit():
							deposit_amount = int(deposit_amount)
							if deposit_amount == 0:
								print("\t0 cannot be added")
							else:
								balances[username] += deposit_amount
								transaction_history[username].append(f"\t{deposit_amount} added on date")
								print(f"\t{deposit_amount} are added in your account, now your current amount is {balances[username]}")
						else:
							print("\tYour payment method is wrong")
					elif menu_choice == "4":
						current_pin = input("\tEnter your current pin:")
						if current_pin == users_pin[username]:
							new_pin = input("\tEnter your new pin:")
							users_pin[username] = new_pin
							print("\tYour pin is updated")
						else:
							print("\tYour current pin is wrong")
					elif menu_choice == "5":
						if transaction_history[username] == []:
							print("\tNo transaction history yet")
						else:
							for record in transaction_history[username]:
								print(record)
					elif menu_choice == "6":
						print("\tNow you are logged out")
						break
					else:
						print("\tYour choice is wrong")
			else:
				# 3 galat tries pe account 30 second ke liye lock kar do
				print("\tYour account is rejected for 30 seconds")
				lock_until[username] = time.time() + 30
				continue
		else:
			print("\tYour name is not registered")

	# --- 2. CREATE NEW ACCOUNT ---
	elif choice == "2":
		while True:
			new_name = input("\tEnter your name:")
			if new_name in users_pin:
				print("\tThis name is already taken")
				continue
			else:
				new_pin = input("\tEnter A Strong pin:")
				users_pin[new_name] = new_pin
				transaction_history[new_name] = []
				balances[new_name] = 0
				print("\tYour account is created")
				print("\tAuto Login is in progress...")
				username = new_name