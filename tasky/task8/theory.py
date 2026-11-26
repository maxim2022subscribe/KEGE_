from itertools import *
for val in product("ФОКУС", repeat = 5):
    val = "".join(val)

for pos, val in enumerate(product("ФОКУС", repeat = 5)):
    val = "".join(val)
    print(val)