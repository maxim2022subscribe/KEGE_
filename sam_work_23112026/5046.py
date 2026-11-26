ans = []
for N in range(1,300):
    nb =bin(N)[2:]
    if N%3==0:
        nb = nb + nb[-3:]
    else:
        nb = nb + bin((N%3)*3)[2:]
    R = int(nb,2)
    if abs(R-130)<20:
        ans.append([N,abs(R-130)])
print(ans)