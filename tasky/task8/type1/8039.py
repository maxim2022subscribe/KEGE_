from itertools import product
alph =  sorted("ТЕОРИЯ")
ans = []
for pos,val in enumerate(product(alph,repeat = 6),start =1):
    val = "".join(val)
    if val[0]!="Р" and val[0]!="Т" and val[0]!="Я" and val.count("И")>=2 and pos%2!=0:
        ans.append(pos)
print(max(ans))