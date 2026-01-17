# Napisz dekorator @loguj , który przed wywołaniem udekorowanej
# funkcji wypisze komunikat Uruchamiam funkcję [nazwa_funkcji]... , a po jej
# zakończeniu Zakończono funkcję [nazwa_funkcji].

def loguj(fun):
    
    def wrapper():
        print(f"Uruchamiam funkcję {fun.__name__}")
        fun()
        print(f"Zakończono funkcję {fun.__name__}")
    
    return wrapper

@loguj
def new_function():
    print("Działanie funkcji")

# Wywołujemy funkcję
new_function()
