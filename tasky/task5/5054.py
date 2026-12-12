ans = []
for N in range(1,10_000):
    nb = f"{N:b}"
    if N%2==0:
        nb = "10" + nb
    else:
        nb ="1" + nb + "01"
    R = int(nb,2)
    if N == 4 or N==5:
        print(N,R)
    if N>=17:
        ans.append(R)
print(min(ans))