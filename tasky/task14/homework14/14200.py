from string import printable as p
def convert(num,sys):
    res = ""
    while num:
        res += str(p[num%sys])
        num//= sys
    return res[::-1] if res else "0"
ans = []
for x in range(1,2031):
    num = 2**2025 + 2**2024 - 2**2021 - x
    nb = convert(num,4)
    ans.append([nb.count("0"),x])
print(max(ans))