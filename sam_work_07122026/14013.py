def convert(num,sys):
    R = ""
    while num:
        R += str(num%sys)
        num//=sys
    return R[::-1] if R else "0"

num = 2*729**1021 - 2*243**1022+81**1023 - 2*27**1024 - 1025

print(convert(num,3))
print(convert(num,3).count("0"))