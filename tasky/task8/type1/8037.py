from itertools import product
alph =  sorted("ПОБЕДА")
print(alph)
ans = []
for pos,val in enumerate(product(alph,repeat = 6),start =1):
    val = "".join(val)
    if pos%2==0 and val[0]=="О" and (val.count("П")==1 and val.count("О")==1 and val.count("Б")==1 and val.count("Е")==1 and val.count("Д")==1 and val.count("А")==1 ):
        ans.append(pos)
print(max(ans))