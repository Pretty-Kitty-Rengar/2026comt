binary=float(input("2진수 입력>> "))
decimal=binary//100%2*4+binary//10%2*2+binary//1%2+binary*10//1%2/2+binary*100//1%2/4
print("변환된 10진수 :",decimal)
