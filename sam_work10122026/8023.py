from itertools import product
from string import printable as p
ans = 0
for pos,val in enumerate(product(sorted(p[:9]),repeat = 5),start = 1):
    val = "".join(val)
    if val[0]!="0" and val.count("5")==1:
        for x in p[:9]:
            if f"{x}{x}" in val:
                val = val.replace(f"{x}{x}","*")
        if "*" not in val:
            ans+=1
print(ans)