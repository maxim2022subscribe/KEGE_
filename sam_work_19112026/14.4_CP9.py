from string import printable as p
def convert(num,sys):
    R = ""
    while num:
        R += p[num%sys]
        num//=sys
    return R[::-1] if R else "0"

nummo = 3*3125**8 + 2*625**7 -4*625**6 + 3*125**5 - 2*25**4 - 2025
numb = convert(nummo,25)
print(numb)
print(numb.count("0"))
