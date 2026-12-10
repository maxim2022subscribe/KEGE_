def convert(num,sys):
    R = ""
    while num:
        R += str(num%sys)
        num//=sys
    return R[::-1] if R else "0"

ans = []
for N in range(1,10_000):
    nb = convert(N,3)
    if N%3==0:
        nb= "1" + nb + "02"
    else:
        nb = nb + convert((N%3)*4,3)
    R = int(nb,3)
    if N == 6 or N == 12:
        print(N,R)
    if R < 199:
        ans.append(N)
print(max(ans))