# Użyj funkcji reduce() , aby obliczyć iloczyn (wynik mnożenia)
# wszystkich liczb w liście [1, 2, 3, 4, 5]

from functools import reduce

num_list = [1, 2, 3, 4, 5]

num_prod = reduce(lambda ak, num: ak * num, num_list)

print(num_prod)