# Zdefiniuj kursy w słowniku, np. kursy = {"USD": 4.0, "EUR": 4.3} .
# W pętli while True zapytaj użytkownika o kwotę w PLN i walutę (USD/EUR).
# Użyj if-elif-else , aby sprawdzić wybraną walutę i obliczyć wynik.
# Sformatuj wynik do dwóch miejsc po przecinku, używając f-stringa.
# Zapytaj użytkownika, czy chce kontynuować. Jeśli odpowie "nie", użyj break .

exchange = {"USD" : 4.0, "EUR": 4.3}
result = 0

while True:
    value = float(input("Podaj kwotę w PLN: \n"))
    currency = input("Podaj walutę USD lub EUR \n").strip().upper()

    if currency in exchange:
        result = value / exchange[currency]
        break
    else:
        print("Nieprawidłowa waluta")

print(f"{result:.2f}")
    