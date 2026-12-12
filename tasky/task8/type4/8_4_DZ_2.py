from itertools import product
from string import printable as p
ans = 0

for val in product(p[:13],repeat = 7):
    val = "".join(val)
    for x in p[1:13:2]:
        val = val.replace(x,"*")
    for x in p[13:2]:
        val = val.replace(x,"-")
    if val[0] != "0" and val.count("b")==2 and ("**" not in val and "--" not in val):
        ans+=1
print(ans)