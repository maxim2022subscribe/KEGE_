from itertools import product
alph =  sorted("СТРОКА")
ans = []
for pos,val in enumerate(product(alph,repeat = 5),start =1):
    val = "".join(val)
    if val[0]!="А" and val[0]!="Л" and val.count("С")==1 and pos%2!=0:
        ans.append(pos)
print(max(ans))