from itertools import product
from string import printable as p
ans = 0
for val in product(p[:9],repeat = 7):
    val = "".join(val)
    if val[0] != "0" and val.count("8")==1 and val[0] not in p[1:9:2] and val[-1] not in p[0:9:2]:
        ans +=1
print(ans)