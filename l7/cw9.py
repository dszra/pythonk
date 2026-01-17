# # Stwórz dekorator @powtorz(n) , który przyjmuje argument n i
# # powoduje, że udekorowana funkcja zostanie wykonana n razy.



def powtorz(funkcja):
    def wrapper(name, n):
        for _ in range(n):
            funkcja(name)
    return wrapper
@powtorz
def funkcja(name):
    print(f"Hello World!, {name}")
funkcja("Maciek", 10)
