a = int(input('Введите четырёхзначное число:'))
a1 = a // 1000
a2 = a // 100 % 10
a3 = a % 100 //10
a4 = a % 10
sum = a1 + a2 + a3 + a4
inv = a4 * 1000 + a3 * 100 + a2 * 10 + a1
print(a1)
print(a2)
print(a3)
print(a4)
print(sum)
print(inv)