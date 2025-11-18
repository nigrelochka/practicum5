gpden=int(input())
gal=gpden//(29*17)
sikl=(gpden%(29*17))//29
knat=(gpden%(29*17))%29
if gal>0:
    print(f'{gal} галлеонов')
if sikl>0:
    print(f'{sikl} сиклей')
if knat>0:
    print(f'{knat} кнатов')
