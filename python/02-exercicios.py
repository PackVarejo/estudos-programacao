# Exercícios de Python — resolva um por vez

# 1. Maior de dois números
def maior(a, b):
    return a if a > b else b

print(maior(10, 25))  # esperado: 25

# 2. Soma de 1 a 100
total = sum(range(1, 101))
print(total)  # esperado: 5050

# 3. Contar pares numa lista
numeros = [3, 8, 12, 7, 20, 15, 4]
pares = [n for n in numeros if n % 2 == 0]
print(len(pares), pares)

# 4. TODO: crie uma função que recebe uma lista de notas
#    e retorna a média.
# 5. TODO: crie uma função que conta as vogais de uma palavra.
