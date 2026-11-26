for N in range(0,10_000):
    nb = bin(N)[2:]
    if N%2==0:
        nb = nb + "0"
    else:
        nb = nb + "1"
    if nb.count("1")%3==0:
        nb = "11" + nb[2:]
    else:
        nb = "10" + nb[2:]
    R = int(nb,2)
    print(R,N)
    if R>=26:
        print(N)
        break