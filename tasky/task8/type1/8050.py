from itertools import product
ans = []
for pos,val in enumerate(product(sorted("АПРЕЛЬ"),repeat=6),start=1):
    val = "".join(val)
    if val[0] not in "АЛ" and val.count("П")>=2 and pos%2!=0:
        ans.append(pos)
print(min(ans))