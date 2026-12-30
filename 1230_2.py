import random

cost = int(input('시작하려면 500원을 투입하세요: '))
while cost != 500:
    cost = int(input('500원을 다시 투입하세요: '))
print()
hit = 0
homerun = 0

for i in range(1, 6):
    swing = int(input('{}회 스윙 위치(1~9)를 입력하세요: '.format(i)))
    while swing > 9 or swing < 1:
        swing = int(input('{}회 스윙 위치(1~9)를 다시 입력하세요: '.format(i)))
    pitch = random.randint(1,9)
    print('투구 위치는 {}이다. 스윙 위치는 {}이다.'.format(pitch, swing))
    if swing == pitch + 1 or swing == pitch - 1:
        print('안타이다.')
        hit = hit + 1
    elif swing == pitch:
        print('홈런이다.')
        homerun = homerun + 1
    else:
        print('헛스윙이다.')
    print()
        
print('게임 종료 안타 개수는 {}개이다. 홈런 개수는 {}개이다..'.format(hit, homerun))
