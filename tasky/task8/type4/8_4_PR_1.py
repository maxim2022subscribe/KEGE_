from itertools import permutations,product
ans = 0


for val in set(permutations("ВОРОТА", r=6)):
    val = "".join(val)
    for i in "ОА":
        val = val.replace(i,"*")
    if "**" not in val:
        ans +=1
print(ans)







ans = 0

for val in set(permutations("ВОРОТА",r=6)):
    seto = 1
    val = "".join(val)
    for x in product("ОА",repeat = 2):
        x = "".join(x)
        if x in val:
            seto=0
    if seto == 1:
        ans +=1

print(ans)

