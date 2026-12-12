def convert(num,sys):
    r = ""
    while num:
        r += str(num%sys)
        num//=sys
    return r[::-1] if r else "0"
print()
ans = []
for N in range(1,10_000):
    nb = convert(N,8)
    if (nb.count("2") + nb.count("4") + nb.count("6"))%2!=0:
        nb = nb[-3:] + "46"
    else:
        nb = convert((int(nb,8)%8)*5,8) + nb
    R = int(nb,8)
    if N == 12 or N == 777:
        print(N,R)

    if R == N:
        ans.append(N)
print(min(ans))