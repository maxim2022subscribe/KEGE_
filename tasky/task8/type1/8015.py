from itertools import product
ans = []
slof = sorted("ЦАПЛЯ")
for pos,val in enumerate(product(slof,repeat = 5),start = 1):
    val = "".join(val)
    if val.count("А") <= 1 and val.count("Ц")==2 and val.count("Л")==0:
        ans.append(pos)
print(min(ans))