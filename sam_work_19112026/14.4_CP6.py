Fr = 2
i = 10
V = 30*1000
t = 150
v = 140_000
Fr2 = Fr/2
V2 = V/1.5
i2 = i/5
t2 = t/3

tt1 = (((Fr*i*V*t)*12 / v) /60 ) /60

tt2 = (((Fr2*i2*V2*t2)*12 / v) /60 ) /60

print(tt1,tt2,tt1-tt2)