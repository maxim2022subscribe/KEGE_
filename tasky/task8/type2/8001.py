from itertools import product

ans = 0

for val in product("ВИШНЯ", repeat = 6):
    val = "".join(val)
    if val[0] != "Ш" and val.count("В")<=1 and val[-1] not in "ИЯ":
        ans +=1
print(ans)
print(3*4**4*2 + 4**4*2 +3*4**4*2 + 3*4**4)