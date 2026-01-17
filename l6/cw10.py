# Stwórz funkcję sprawdz_haslo(haslo: str) -> bool .
# Funkcja powinna sprawdzać, czy hasło spełnia następujące warunki i zwracać True lub
# False :
# Ma co najmniej 8 znaków.
# Zawiera co najmniej jedną wielką literę.
# Zawiera co najmniej jedną cyfrę. Napisz do niej pełną dokumentację (docstring i
# adnotacje)



def check_pass(password: str) -> bool:
    '''
    Docstring for check_pass
    
    :param password: Description
    :type password: str
    :return: Description
    :rtype: bool
    Funkcja if sprawdza czy hasło ma 8 lub więcej znaków, czy hasło zawiera przynajmniej jedną wielką literę i czy hasło zawiera cyfrę
    '''
    if len(password) >= 8 and any(char.isupper() for char in password) and any(char.isdigit() for char in password):

        return True
    else:
        return False
    
print(check_pass("qwerriT3")) # Poprawne hasło
print(check_pass("qwedrriT")) # Brak cyfry
print(check_pass("qiT3")) # Za krótkie
print(check_pass("qwerritt3")) # Brak dużej litery
