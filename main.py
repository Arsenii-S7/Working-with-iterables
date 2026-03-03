# Функция map Python

a = [-1,2,-3,4,-5]
d = [16,26,72,49]

# b = map(abs, a)
# print(b)

b = list(map(abs, a))
# print(b)
g = [abs(i) for i in a ]  # Аналог с использованием генератора списокв
# print(g)

import math
b = list(map(math.sqrt, d)) # используем импорт и функции с map
# print(b)


# Использование собственной функции с map
#1
def f(x):
    return x**3
s = list(map(f, a))
# print(s)

#2
string2 = ['hello', 'goodbye', 'python']
s = list(map(str.upper, string2))
# print(s)
string2 = ['hello', 'goodbye', 'python']
g = [elem.upper() for elem in string2] # Аналог с использованием генератора списокв
# print(g)
s = list(map(len, string2))
# print(s)




# Использование собственной функции с map
#3
string3 = ['hello', 'goodbye', 'python', 'great']
def f(x):
    return x[::-1]
s = list(map(f, string3))
# print(s)


# Анонимные функции с map
string3 = ['hello', 'goodbye', 'python', 'great']
l = list(map(lambda x: x[::-1], string3))
# print(l)
l = [i[::-1] for i in string3] # Аналог с использованием генератора списокв
# print(l)


string4 = ['hello', 'goodbye', 'Gottcha']
h = list(map(list, string4))
hs1 = list(map(sorted, string4)) # все заглавные буквы идут перед строчными G - первая,  a - вторая
hs2 = list(map(lambda k: sorted(k, key=str.lower), string4))  # вывод по алфавиту
# print(h)
# print(hs1)
# print(hs2)





# nums1 = int(input())
# print(nums)
# print(type(nums))

# nums2 = input()
# print(nums2)
# print(type(nums2))

# nums3 = list(map(int, input().split()))
# print(nums3)














# Функция filter Python

# Использование собственной функции с filter
def f(x):
    return x > 10

a = [12, 998, 54, 0, 143, 234, 4, 7, 10, 56, 87, 1224]
# b = filter(f, a)
# print(b)
b = list(filter(f, a))
# print(b)

b = [i for i in a if i>10] # Аналог с использованием генератора списокв
# print(b)





# Использование встроенной функции с filter
a = [12, 998, 54, 0, 143, 234, 4, 7, 10, 56,'hello', 87,'', 1224, ' ']
f1 = list(filter(bool, a)) # фильтруем значения bool - не пустые значения (0, '' не входит)
# print(f1)

f2 = list(filter(None, a)) # Аналог с использованием None
# print(f2)





# Анонимные функции с filter

m = ['carrot', 'patoto','tomato','beetroot', '52']
s = list(filter(lambda x: len(x)>7, m))
# print(s)

j = 'jirinfjrnf23449dr4i493jrk'
s = list(filter(str.isdigit, j))
# print(s)





cities = {
    "Москва": 13.1,
    "Париж": 2.1,
    "Токио": 14.0,
    "Нью-Йорк": 8.5,
    "Берлин": 3.7,
    "Пекин": 21.5,
    "Лондон": 8.9,
    "Прага": 1.3
}

# n = list(filter(lambda x: cities[x], cities))
# print(n)




# Функция zip Python



a = [5, 6, 7, 8]
b = [100, 200, 300, 40]

# for i in range(4):
#     print(a[i], b[i])
#


# res1 = zip(a,b)
# print(res1)
# res1 = list(zip(a,b))
# print(res1)

z = [5, 6, 7, 8]
l = [100, 200, 300, 90]

res2 = list(zip(z,l))
# print(res2)

# for i in res2:
#     print(i)   # обход списка





z = [5, 6, 7, 8]
l = [100, 200, 300, 90]
c = 'abcd'
res3 = list(zip(z,l,c))
# print(res3)

# for i in res3:
#     print(i)   # обход списка


# for i in zip(z,l,c):
#     print(i)
#
# for t1, t2, t3  in zip(z,l,c):
#     print( t1, t2, t3 )





z = [5, 6, 7, 8]
l = [100, 200, 300, 90]
c = 'abcd'

res4 = zip(z, l, c)
# print(list(res4))

col1, col2, col3 = zip(*res4)
# print(col1, col2, col3)






















# Функция enumerate Python



a = [10,20,30,40]

# print(list(enumerate(a)))


# print(list(enumerate(a,1)))

# for para in enumerate(a):
#     print(para)

# for index, val in enumerate(a,1):
#     print(index, val)

# for index, val in enumerate(a):
#     a[index] += 1
# print(a)

s = "hello"
#
# for index, val in enumerate(s,10):
#     print(index, val)

d = {'a': 1, 'b':2}
# print(list(enumerate(d)))
#
# for index, val in enumerate(d):
#     print(index, val)








# Функция all/ any Python
a = ['ddd', 'fff']
# print(all(a)) #True

a = ['ddd', '']
# print(all(a)) #False


b = ['ddd', 'fff', '', 'tttt', 'gg']
# print(any(b))#True
b = [1,2,3,0,5]
# print(all(b))#False



a = 100
condition1 = a > 50
condition2 = a % 2 == 0
condition3 = a > 100
print(all([condition1,condition2,condition3]))
print(any((condition1,condition2,condition3)))






#creative work

# def capitals(word):
#     return [i for i in range(len(word)) if word[i].isupper()]
# #
# print(capitals("CodEWaRs"))


# def capitals(word):
#     return list(filter(lambda x: word[x].isupper(), range(len(word))))
# #
# print(capitals("CodEWaRs"))
#
# def capitals(word):
#
#     pairs = enumerate(word)
#
#     filtered_pairs = filter(lambda x: x[1].isupper(), pairs)
#
#     res = list(map(lambda x: x[0], filtered_pairs))
#
#     return res
#
# print(capitals("CodEWaRs"))

# def capitals(word):
#     return [i for i, char in enumerate(word) if char.isupper()]
# print(capitals("CodEWaRs"))
#
#
#
#
# def array_diff(a, b):
#     return list(set(a) - set(b))
#
# print(array_diff([1,2,2],[1]))
#
#
# def array_diff(a, b):
#     return list(filter(lambda x: x not in b, a))
# print(array_diff([1,2,2],[1]))



# def duplicate_encode(word):
#     count = {}
#     word = word.lower()
#     for char in word:
#         count[char] = count.get(char, 0) + 1
#
#     res = ''
#
#
#     res = ''.join(map(lambda char: ')' if count[char]> 1 else '(', word))
#
#     return res


# print(duplicate_encode("recede"))




# def duplicate_encode(word):
#     word = word.lower()
#     return "".join(map(lambda char: ")" if word.count(char) > 1 else "(", word))
#
#
#
#
#
#
# def delete_nth(order, max_e):
#     res = []
#     counts = {}  # Здесь храним: сколько раз мы уже встретили каждое число
#
#     for x in order:
#         # 1. Обновляем счетчик для текущего числа
#         counts[x] = counts.get(x, 0) + 1
#
#         # 2. Если мы встретили это число меньше или столько же раз, сколько разрешено
#         if counts[x] <= max_e:
#             res.append(x)
#
#     return res


# Проверка:
# print(delete_nth([1, 2, 3, 1, 2, 1, 2, 3], 2))
# Выведет: [1, 2, 3, 1, 2, 3] (третья единица и третья двойка удалены)
