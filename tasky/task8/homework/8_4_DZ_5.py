from itertools import permutations
ans = 0

for val in set(permutations("СОРТИРОВКА")):
    val = "".join(val)
    val = "".join(map(lambda x: "*" if x in "ОИА" else "-",val))
    if "***" not in val and "---" not in val:
        ans +=1
print(ans)