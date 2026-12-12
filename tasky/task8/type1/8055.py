from itertools import product
ans = []
for pos,val in enumerate(product(sorted("СОЛНЦЕ"),repeat=6),start=1):
    val = "".join(val)
    if val[0] not in "ЦН" and val.count("Ц") == 1 and val.count("Н") == 1 and pos%2!=0:
        ans.append(pos)
print(max(ans))