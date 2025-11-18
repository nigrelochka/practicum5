x=int(input())
if x%10==0 or x%10==5 or x%10==6 or x%10==7 or x%10==8 or x%10==9:
    print(f'{x} попугаев')
elif x%10==1:
    print(f'{x} попугай')
elif x%10==2 or x%10==3 or x%10==4:
    print(f'{x} попугая')
