def convert(num,sys):
    R = ""
    while num:
        R += str(num%sys)
        num//=sys
    return R[::-1] if R else "0"
ans = []
for x in range(1,2031):
    num = 7**170 + 7**100 - x
    nb = convert(num,7)
    if nb.count("0") == 70:
        ans.append(x)
print(max(ans))