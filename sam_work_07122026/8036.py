from itertools import product
ans = 0

for pos,val in enumerate(product("ДГИАШЭ",repeat = 5),start = 1):
    val = "".join(val)
    if val[0] not in "ИАЭ" and val[-1] not in "ДШГ":
        ans+=1
print(ans)
