# Napisz program, który oblicza cenę biletu. Cena bazowa to 100 PLN.
# Jeśli użytkownik jest studentem ( tak/nie ) LUB ma mniej niż 18 lat, przysługuje mu 50%
# zniżki. Użyj operatorów or i and 

price = 100
student = "tak"
age = 19

if student == "tak" or age < 18:
    print(f"Przysługuje ci zniżka, twoja cena to {price * 0.5}")
else:
    print(f"Nie przysługuje ci zniżka, twoja cena to {price}")