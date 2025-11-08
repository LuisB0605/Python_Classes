numbers = {1:'uno', 2:'dos', 3:'tres'}
print(numbers[2])

information = {'nombre': 'Luis',
               'apellido': 'Bohorquez',
               'altura': 1.75,
               'edad': 28}
print(information)
del information['edad']
print(information)

claves = information.keys()
print(claves)
#print(type(claves))
values = information.values()
print(values)
pairs = information.items()
print(pairs)



contacts = { 'Luis': {'apellido': 'Bohorquez',
               'altura': 1.75,
               'edad': 28},
             'Ariel': {'apellido': 'Sanchez',
               'altura': 1.70,
               'edad': 33}}
print(contacts['Ariel'])