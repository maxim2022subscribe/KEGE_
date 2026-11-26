from turtle import *
tracer(0)
m = 10
for i in range(2):
    fd(3*m)
    rt(90)
    fd(20*m)
    rt(90)
up()
bk(8*m)
rt(90)
fd(9*m)
lt(90)
down()
for i in range(2):
    fd(16*m)
    rt(90)
    fd(8*m)
    rt(90)

for x in range(0,4): # 4
    for y in range(-17,-8): # 9
        teleport(x*m,y*m)
        dot(3,"red")
print(4*21 + 17*9 - 4*9)
update()
done()
