from itertools import product
from string import printable as p
print(p[:7:2])
ans = 0
for val in product(p[:7],repeat=7):
    val = "".join(val)
    if val[0]!="0":
        for x in p[:7:2]:
            val = val.replace(x,"*")
        if val.count("*") == 2:
            ans+=1
print(ans)