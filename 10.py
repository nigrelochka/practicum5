pin=int(input())
if len(str(pin))==4:
    c = set()
    for i in range(4):
        c.add(str(pin)[i])
    if len(c)==4:
        if pin<1900 or pin>2050:
            print('OK')
        else:
            print('ERROR')
    else:
        print("ERROR")
else:
    print("ERROR")