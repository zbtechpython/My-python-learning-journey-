with open("ZB.txt", "a") as f:
	pass
# function
def menu():
    print("\t 1.game add kro")
    print("\t 2.sari games dekho")
    print("\t 3.games delete kro")
    print("\t 4.game search kro")
    print("\t 5.Exit")

# program ka asli kaam shuru
while True:
    menu()
    choice = input("Enter you choice: ").strip()

    if choice == "":
        print("aap ny kch nai chuna")
        continue

    elif choice == "1":
        # 1 ki conditions
        while True:
            f = open("ZB.txt", "r")
            drr = f.read().splitlines()
            game = input("Enter you game: ").strip()
            if game == "":
                print("aap ny kch nai chuna")
                continue
            elif game in drr:
                print("ye game phly sy mojod h")
                continue
            else:
                f = open("ZB.txt", "a")
                f.write(f"{game} \n")
                print("add ho Gai h")
                f.close()
                break

    elif choice == "2":
        # 2 ki conditions
        f = open("ZB.txt", "r")
        ae = f.read()
        if ae == "":
            print("abi tk aapny ny koi game aad nai ki h")
        else:
            print(f"aapki ab tk ki sari games h\n {ae}")

    elif choice == "3":
        f = open("ZB.txt", "r")
        data = f.read().splitlines()
        de = input("enter your game: ").strip()
        if de == "":
            print("No game entered")
        else:
            with open("ZB.txt", "r") as f:
                pdi = f.readlines()

            list = []
            mila = False
            for i in pdi:
                if de ==i.strip():
                    mila = True
                else:
                    list.append(i)

            with open("ZB.txt", "w") as f:
                f.writelines(list)

            if mila:
                print("delete ho gya h")
            else:
                print("ye to game hi nai h")

    elif choice == "4":
        while True:
            f = open("ZB.txt", "r")
            qw = f.read().splitlines()
            aaa = input("enter your game that you serach: ").strip()
            if aaa == "":
                print("kch nai likha")
                continue
            elif aaa not in qw:
                print("game not found")
                break
            else:
                print("g game mil gya h")
                break

    elif choice == "5":
        print("Now your exit")
        break
    else:
    	print("wrong choice")