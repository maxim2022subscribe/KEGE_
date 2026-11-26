from itertools import product
ans = 0
shinobi = sorted("ШКОЛА")
for val in product(shinobi,repeat = 3):
    val = "".join(val)
    if val.count("К")==1:
        ans +=1
print(ans)