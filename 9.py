b1,b2,b3=map(int,input().split())
if b1>=b2 and b1>=b3:
    if b2>=b3:
        print(b1,b2,b3)
    else:
        print(b1,b3,b2)
elif b2>=b1 and b2>=b3:
    if b1>=b3:
        print(b2,b1,b3)
    else:
        print(b2,b3,b1)
else:
    if b1>=b2:
        print(b3,b1,b2)
    else:
        print(b3,b2,b1)



