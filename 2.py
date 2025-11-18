import turtle as t
xc=int(input())
yc=int(input())
r=int(input())
x=int(input())
y=int(input())
rast=((xc-x)**2+(yc-y)**2)**0.5
if rast>r:
    m='точка за пределами окружности'
elif rast==r:
    m='точка лежит на окружности'
else:
    m='точка внутри окружности'
t.pu()
t.goto(xc,yc-r)
t.pd()
t.circle(r)
t.pu()
t.goto(x,y)
t.dot(5)
t.goto(-80,-150)
t.write(m)
t.done()

