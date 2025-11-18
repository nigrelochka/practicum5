d1=int(input())
d2=int(input())
d3=int(input())
if d1==d2==d3:
    print('3')
elif d1==d2 or d1==d3 or d2==d3:
    print('2')
else:
    print('0')
