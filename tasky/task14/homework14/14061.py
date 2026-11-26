from string import printable as p
ans = []
for x in p[:22]:
    num1 = int(f"27{x}98966",22)
    num2 = int(f"26{x}33",22)
    num3 = int(f"522{x}5",22)
    num = num1+num2+num3
    if num%21 == 0:
        ans.append([x,num//21])
print(max(ans))