from itertools import permutations

ans = 0

for val in set(permutations("КИДАЛА",r=5)):
    val = "".join(val)
    if "АА" not in val :
        ans+=1
print(ans)
