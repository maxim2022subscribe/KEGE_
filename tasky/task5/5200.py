def convert(num,sys):
    r = ""
    while num:
        r += str(num%sys)
        num//=sys
    return r[::-1] if r else "0"
for N in range(1,10_000):
    nb = convert(N,8)
    if (nb.count("2") + nb.count("4") + nb.count("6"))%2!=0:
        nb = nb[:3] + "46"
    else:
        nb = convert((int(nb,10)%8)*5,8) + nb
    R = int(nb,8)
    if R == N:
        print(N)
        break