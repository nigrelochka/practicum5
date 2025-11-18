x=int(input())
if x%10==x//1000:
    if (x%10)%10==((x%10)%10)%10:
        print('настоящее')
else:
    print('кривое')