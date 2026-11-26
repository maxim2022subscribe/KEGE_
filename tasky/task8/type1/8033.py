from itertools import product
alph =  sorted("ЯНВАРЬ")
print(alph)
ans = []
for pos,val in enumerate(product(alph,repeat = 5),start =1):
    val = "".join(val)
    if val[0]!="Я" and val.count("Ь")<=1 and not "ЯЯ" in val:
        ans.append(pos)
print(max(ans))