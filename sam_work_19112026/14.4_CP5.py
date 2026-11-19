i = 20
wh = 3840*2160
wh2 = 1280*720

I = i*wh
d = 2322000*1024*8
for i2 in range(1,100):
    I2 = i2*wh2
    if abs(I2 - I) * 120 == d:
        print(i2)
        break
N = 2**8
print(N)