from itertools import permutations

ans = 0
for val in set(permutations("ПРОБНИК")):
    val = "".join(val)
    if val[0] in "ПРБНК" and val[-1] in "ПРБНК":
        for i in "ОИ":
            val = val.replace(i,"*")
        if "**" not in val:
            ans += 1
print(ans)