ans = []
for N in range(1,10_000):
    nb = bin(N)[2:]
    if nb.count("1")%2==0:
        nb = "10" + nb[2:] + "0"
    else:
        nb = "11" + nb[2:] + "1"
    R = int(nb,2)
    if N in (6,4):
        print(N,R)
    if R <=19:
        ans.append(N)
print(max(ans))
