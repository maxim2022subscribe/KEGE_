from itertools import product
val1 = list(map(lambda x: "".join(x),product("КОНЕЦ",repeat=5)))
val2 = list(map(lambda x: "".join(x),product("ДРАКОН",repeat=5)))
print(val1)
print(val2)
ans = 0

for vv1 in val1:
    ans += 1 if vv1 not in val2 else 0
for vv2 in val2:
    ans += 1 if vv2 not in val1 else 0
print(ans)