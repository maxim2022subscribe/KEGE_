from itertools import product

mexxx = sorted("БМЮРН")
ans = []
for pos,val in enumerate(product(mexxx,repeat=6),start=1):
    val = "".join(val)
    if pos%2!=0:
        if val[0]!="М" and val.count("Р")>=2 and val.count("Ю")==0:
            ans.append(pos)
print(max(ans))