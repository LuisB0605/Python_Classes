#Crear un iterador para los numeros impares

#Limite
limit = 10

#Crear iterador
odd_iter = iter(range(1,limit+1,2))

#Usar el iterador
for num in odd_iter:
    print(num)