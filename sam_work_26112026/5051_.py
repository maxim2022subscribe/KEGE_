def convert(num,sys):
    R = ""
    while num:
        R += str(num%sys)
        num//=sys
    return R[::-1] if R else "0"

for N in range(1,10_000):
    nb = convert(N,3)
    if N%3==0:
        nb = "1" + nb + "02"
    else:
        nb = nb + convert((N%3)*5,3)
    R = int(nb,3)
    if N in (11,12):
        print(N,R)
    if R>=177:
        print(N,R)
        break
