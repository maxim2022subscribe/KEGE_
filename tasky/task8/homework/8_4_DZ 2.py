from string import printable as p
from itertools import product
ans = 0
print(ans)
for val in product(p[:12],repeat=7):
    val = "".join(val)
    if val[0]!="0":
        if val.count("b")==2:
            val = "".join(map(lambda x: "*" if x in p[1:12:2] else "-",val))
            #print(val)
            if "--" not in val and "**" not in val:
                ans+=1
print(ans)