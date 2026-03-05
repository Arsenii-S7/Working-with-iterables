# Метод format

name = 'Валерий'
mid_name = 'Дмитриевич'
Balance = 500

# a = ''' Уважаемый, {0} {1}, баланс на вашем счете составляет {2} руб.'''.format(name, mid_name, Balance)
# print(a)


# a = ''' Уважаемый, {0} {1}, баланс на вашем счете составляет {0} руб.'''.format(name, mid_name, Balance)
# print(a)



# a = ''' Уважаемый, {n} {m}, баланс на вашем счете составляет {b} руб.'''.format(n = name, m = mid_name,b = Balance)
# print(a)

# a = ''' Уважаемый, {0} {1}, баланс на вашем счете составляет {2} руб.'''.format(name, mid_name, Balance)
# print(a)


# F - string

name = 'Валерий'
mid_name = 'Дмитриевич'
Balance = -500

# a = f''' Уважаемый, {name} {mid_name}, баланс на вашем счете составляет {Balance} руб.'''
# print(a)
#
#
# a = f''' Уважаемый, {name.lower()} {mid_name.upper()}, баланс на вашем счете составляет {abs(Balance)} руб.'''
# print(a)


d = {
    'name': 'Валерий',
    'mid_name': 'Дмитриевич',
    'Balance': 750
}


# a = f" Уважаемый, {d['name']} {d['mid_name']}, баланс на вашем счете составляет {d.get('Balance', 0)} руб."
# print(a)
#
# a = f" Уважаемый, {d['name']} {d['mid_name']}, баланс на вашем счете составляет {d.get('B', 0)} руб."
# print(a)




L = [
    ['Валерий', 'Дмитриевич', 750],
    ['Савелий', 'Дмитриевич', 1000],
    ['Иван', 'Александрович', 500]
]
# print(L)
#
# for i in L:
#     print(i)


# for name, mid_name, Balance in L:
#     print(name, mid_name, Balance)


# for name, mid_name, Balance in L:
#     text = f''' Уважаемый, {name} {mid_name}, баланс на вашем счете составляет {Balance} руб.'''
#     print(text)









Gender = {
    'm': 'Уважаемый',
    'f': 'Уважаемая'
}



L = [
    ['Валерий', 'Дмитриевич', 750, 'm'],
    ['Савелий', 'Дмитриевич', 1000, 'm'],
    ['Иван', 'Александрович', 500, 'm'],
    ['Анна', 'Валентиновна', 1500, 'f']
]

for name, mid_name, Balance, g in L:
    text = f''' {Gender[g]}, {name} {mid_name}, баланс на вашем счете составляет {Balance} руб.'''
    print(text)