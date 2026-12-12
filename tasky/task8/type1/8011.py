from string import printable as p
from itertools import product
ans = 0
for val in product(p[:7],repeat=6):
    val = "".join(val)
    if val[0]!="0" and val.count("6")==1:
        val = "".join(map(lambda x: "*" if x in p[:7:2] else "-",val))
        if "**" not in val and "--" not in val:
            ans+=1
print(ans)