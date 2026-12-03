from itertools import *

# в алфавитном порядке
    #alph = sorted("ФОКУС")
#в обратном порядке
    #alph = sorted("NDOOR", reverse = True)

for val in product("ФОКУС", repeat = 5):
    val = "".join(val)

for pos, val in enumerate(product("ФОКУС", repeat = 5)):
    val = "".join(val)
    print(val)
#
print(permutations("12"))
print(*set(permutations("12")))
 # формирует всевомоные перестрановки
for val in set(permutations("12")):
    val = "".join(val) #