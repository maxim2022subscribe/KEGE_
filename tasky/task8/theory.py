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

