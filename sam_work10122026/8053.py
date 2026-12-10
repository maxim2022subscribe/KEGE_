from itertools import product as prd
slv = sorted("ПЛАНЕР")
ans = []
for pos,val in enumerate(prd(slv,repeat=6),start=1):
    val = "".join(val)
    if pos%2!=0:
        if ("П" not in val and "Р" not in val) and val.count("А") == 2 and val.count("Н")==1:
            ans.append(pos)
print(max(ans))