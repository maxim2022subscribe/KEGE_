def convert(num,sys):
    R = ""
    while num:
        R += str(num%sys)
        num//=sys
    return R[::-1] if R else "0"
ans = []
for N in range(1,30_000):
    nb = convert(N,3)
    if N%3==0:
        nb = nb + nb[-2:]
    else:
        nb = nb + convert((nb.count("1")+nb.count("2")*2)*3,3)
    RR = int(nb,3)
    if RR%2!=0 and RR>208:
        ans.append(RR)
print(min(ans))