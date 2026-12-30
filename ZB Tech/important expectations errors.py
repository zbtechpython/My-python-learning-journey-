print("=== MASTER EXCEPTION PROGRAM ===")

# 1. ValueError
try:
    int("Zain")
except ValueError:
    print("1. ValueError: Zain Number nahi hai!")

# 2. TypeError
try:
    x = "5" + 5
except TypeError:
    print("2. TypeError: String + Number nahi hota!")

# 3. ZeroDivisionError
try:
    y = 10 / 0
except ZeroDivisionError:
    print("3. ZeroDivisionError: 0 se Divide nahi hota!")

# 4. FileNotFoundError
try:
    open("meri_file.txt")
except FileNotFoundError:
    print("4. FileNotFoundError: Ye File hai hi nahi!")

# 5. IndexError
try:
    a = [1, 2]
    print(a[5])
except IndexError:
    print("5. IndexError: List me 5 number pe kuch nahi hai!")

# 6. KeyError
try:
    d = {"name": "Zain"}
    print(d["age"])
except KeyError:
    print("6. KeyError: Dictionary me 'age' hai hi nahi!")

# 7. NameError
try:
    print(zain_bhai)
except NameError:
    print("7. NameError: Ye Naam banaya hi nahi!")
finally:
	print("=== Program Khatam! Koi Error Program ko Rok nahi paya! ===")