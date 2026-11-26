from string import printable as p
def convert(num,sys):
    res = ""
    while num:
        res += str(p[num%sys])
        num//= sys
    return res[::-1] if res else "0"
ans = []
for x in range(0,3001):
    num = 9*11**210 + 8*11**150 - x
    nb = convert(num,11)
    if nb.count("0") == 60:
        ans.append(x)
print(max(ans))