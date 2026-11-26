
from itertools import product
alph =  sorted("АВРОТ")
print(alph)
ans = []
for pos,val in enumerate(product(alph,repeat = 6),start =1):
    val = "".join(val)
    if val == "ВОРОТА":
        ans.append(pos)
print(max(ans))