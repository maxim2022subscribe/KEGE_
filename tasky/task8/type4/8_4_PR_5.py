from itertools import permutations
from string import printable as p
print(p[:10])
ans = 0
for val in permutations(p[:10],r=6):
    val = "".join(val)
    if val[0]!="0" and int(val)%4 ==0:
        for x in p[:10:2]:
            val = val.replace(x,"*")
        if "**" not in val:
            ans += 1
print(ans)