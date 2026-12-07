from string import printable as p
def convert(num,sys):
    R = ""
    while num:
        R += p[num%sys]
        num//=sys
    return R[::-1] if R else "0"
for x in range(1,27001):
    cnt = 0
    num = 3*27**9 + 2*27**6 + 27**3 - x
    numb = convert(num,27)
    if numb.count("0")==6:
        print(x)
        break
