from itertools import product
alph =  sorted("БЕРСК")
ans = 0
for x in (5,6,7):
    for pos,val in enumerate(product(alph,repeat = x),start =1):
        val = "".join(val)
        ans+=1
print(ans)