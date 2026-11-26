from string import printable as p
ans = []
for x in p[:22]:
    num1 = int(f"12313{x}57",22)
    num2 = int(f"1{x}34561",22)
    num = num1+ num2
    if num % 21 == 0:
        ans.append([x,num/21])
print(ans)
print(max(ans))
