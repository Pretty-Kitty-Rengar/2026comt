import random

age = int(input("나이 입력>> "))
isParent = input("보호자 동반 여부(예/아니오)>> ")

if age >= 16:
    print('대여 가능')
    coin = random.choice(['앞면', '뒷면'])
    print('동전 결과:', coin)
    if coin == '앞면':
        print('당첨.')
        print('대여료: 무료')
    else:
        print('꽝')
        print('대여료: 1000원')
elif age >= 10 and isParent == '예':
    print('대여 가능')
    print('대여료: 1000원')
else:
    print('대여 불가능')
