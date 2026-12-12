from itertools import permutations
ans = 0

for val in set(permutations("ПАРИЖАНКА")):
    val = "".join(val)
    print(val)
    val = "".join(map(lambda x: "*" if x in "ИА" else "-",val))
    print(val)
    if "***" not in val:
        if val.count("**")==1:
            ans+=1
print(ans)