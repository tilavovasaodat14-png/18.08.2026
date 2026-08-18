i = 1
while i <= 50:
    print(i)
    i = i + 2


yigindi = 0
son = 1
while son >= 0:
    son = int(input())
    if son >= 0:
        yigindi = yigindi + son
print(yigindi)


i = 10
while i >= 1:
    print(i)
    i = i - 1


sanoq = 0
son = 1
while son != 0:
    son = int(input())
    if son != 0:
        sanoq = sanoq + 1
print(sanoq)


n = int(input())
daraja = 1
while daraja <= 5:
    print(n ** daraja)
    daraja = daraja + 1


katta = 0
son = 1
while son != 0:
    son = int(input())
    if son > katta:
        katta = son
print(katta)


n = int(input())
i = 1
while i <= n:
    if n % i == 0:
        print(i)
    i = i + 1


son = int(input())
xonalar = 0
if son == 0:
    xonalar = 1
while son > 0:
    xonalar = xonalar + 1
    son = son // 10
print(xonalar)


i = 1
while i <= 100:
    if i % 3 == 0:
        print(i)
    i = i + 1


kalkulyator = 0
son = 1
while son != 0:
    son = int(input())
    kalkulyator = kalkulyator + son
print(kalkulyator)
