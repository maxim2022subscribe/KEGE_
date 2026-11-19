from math import ceil,log2

N = 10+52+972
i = ceil(log2(N))

for K in range(1,1000):
    I = ceil((i*K)/8)
    mm = I * 2048
    if mm > 172*1024:
        print(K)
        break