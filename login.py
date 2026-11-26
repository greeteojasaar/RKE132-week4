#kasutaja andmete kontroll

username = input("Sisesta kasutajanimi: ")
password = input("Sisesta parool: ")

# if username == "user"
#     if password == "1234":
#         print("Tere tulemast!")
# else:
#     print("Vale kasutajanimi või parool.")

# if username == "user" and password == "1234":
#     print("Tere tulemast!")
# else:
#     print("Vale kasutajanimi või parool.")

if username != "user" or password != "1234":
    print("Vale kasutajanimi või parool!")
else:
    print("Tere tulemast!")