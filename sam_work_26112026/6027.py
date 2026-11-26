from turtle import *
tracer(0)
m = 10
lt(90)
for  i in range(3):
    fd(27*m) # 28
    rt(90)
    fd(12*m) # 13
    rt(90)
up()
fd(4*m)
rt(90)
fd(6*m)
lt(90)
down()
for i in range(4):
    fd(83*m) # 84
    rt(90)
    fd(77*m) # 78
    rt(90)
for x in range(0,7): # 7
    for y in range(0,24): # 24
        teleport(x*m,y*m)
        dot(3,"red")
print(84*78 + 13*28 - 7*24)


update()
done()