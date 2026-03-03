#sort - метод списка, sorted - built in function

a = [32, -1, -400, 25, 38, 90, -6]
b = 'hello world'
c = ('hi', 'zero', 'good job', 'privet')

a.sort()
# print(a)
# b.sort()  #AttributeError
# c.sort() #AttributeError

# print(sorted(a)) # список изменился, но еслии ввызвать # print(a)  - вернет начальный список
# print(a)


a = sorted(a) # список изменился, print(a) - поменял начальный список
# print(a)


b = sorted(b)
# print(b)

c = sorted(c)
# print(c)


# ЧЕМ ОНИ ПОХОЖИ

# m = sorted(m, key = function, reverse=False/True)
# m.sort(   key = function, reverse=False/True )



a = [32, -1, -400, 25, 38, 90, -6]
b = 'hello world'
c = ('hi', 'zero', 'good job', 'privet')

# c = sorted(c, reverse=True)
# print(c)
#
# b = sorted(b, reverse=True)
# print(b)
#
# a = sorted(a, reverse=True)
# print(a)









# Аргумент key | Сортировка


r1 = [-4, 35, 67, -25, 99, 17, 4, 0, 24, 10, -9]
# print(sorted(r))

# изменим вид сортировки с помощью key
# Аргумент key в сортировке:
# 1) Встроенная функция

# print(sorted(r1, key = abs))

# 2) Собственная функция
r2 = [4, 35, 67, 25, 99, 17, 4, 0, 24, 10, 9]
def f(x):
    return x%10

# print(sorted(r2, key = f))

# 3) встроенные методы объекта

r3 = ['ZZZ', 'BBB', 'aaa', 'www','DDD', 'eee']
# print(sorted(r3)) # большие буквы перекрыли маленькие
# print(sorted(r3, key = str.lower)) # алфавитный порядок


# 4) Анонимные функции
r4 = ['ZZZ 79', 'BBB 17', 'aaa 43', 'www 5 ','DDD 800', 'eee 3']
print(sorted(r4, key = lambda x: int(x.split() [1]))) # отсортировали по числам после букв


r5 = ['ZZZ 79', 'BBB 17', 'aaa 43', 'www 800','DDD 800', 'eee 43']
print(sorted(r5, key = lambda x: (int(x.split()[1]), x.split()[0].lower())))
print(sorted(r5, key = lambda x: (int(x.split()[1]), x.split()[0].lower()), reverse=True))








a = ['ZZZ 800', 'aaa 45', 'eee 43', 'ddd 800', 'AaA 43', 'aaa 14']

# Сортировка по числу (второй элемент после пробела)
a = sorted(a, key=lambda x: int(x.split()[1]))

# Сортировка по буквам в обратном алфавитном порядке (регистр игнорируется)
a = sorted(a, key=lambda x: x.split()[0].lower(), reverse=True)

print(a)