# Mając listę liczb [-5, 2, 8, -1, 0, 10] , użyj filter do
# wybrania tylko liczb dodatnich, a następnie map do obliczenia ich kwadratów. Zrób to w
# jednej linijce

num = [-5, 2, 8, -1, 0, 10]

print(list(map(lambda i: i**2, filter(lambda a: a > 0, num))))