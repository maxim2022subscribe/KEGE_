from itertools import product
alph =  sorted("МОЛЬ")
ans = 0
for pos,val in enumerate(product(alph,repeat = 5),start =1):
    val = "".join(val)
    #if not ("ОЬ" in val) and val[0]!="Ь":
    if not("Ь" in val):
        ans+=1
    elif (("МЬ" in val) or ("НЬ" in val)):
        ans+=1
print(ans)