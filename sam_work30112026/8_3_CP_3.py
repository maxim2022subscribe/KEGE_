

def convert(num,sys):
    r = ""
    while num:
        r += str(num%sys)
        num//=sys
    return r[::-1] if r else "0"
ans = []
for N in range(1,10_000):
    nb = convert(N,9)
    if nb[0]=="7":
        nb = "34" + nb.replace("6","3")
    else:
        nb = "3" + nb[1:] + "45"
    R = int(nb,9)
    if R < 2876:
        ans.append(N)
print(max(ans))