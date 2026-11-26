from itertools import product
alph =  sorted("АКЛМНЯ")
print(alph)
ans = []
for pos,val in enumerate(product(alph,repeat = 5),start =1):
    val = "".join(val)
    if val[:2]=="КМ":
        ans.append(pos)
        break
print(max(ans))