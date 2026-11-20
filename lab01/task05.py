sec = int(input('Введите продолжительность в секундах:'))
h = sec // 60 // 60
m = (sec - h * 60 * 60)//60
s = (sec - h * 60 * 60)%60
print(h)
print(m)
print(s)