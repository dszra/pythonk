text = input("Podaj dowolny tekst: \n")
if text == "0":
    print(bool(int(text)))
elif text == "[]":
    print(bool(False))
else:
    print(bool(text))

if bool(text):
    print("Tak")
else:
    print("Nie")