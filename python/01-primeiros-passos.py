# Primeiros passos em Python
# Rode com: python 01-primeiros-passos.py

nome = "Victor"
idade = 25
cidade = "Taboão da Serra"

print(f"Meu nome é {nome}, tenho {idade} anos e moro em {cidade}.")

# Condição: aprovado ou não
nota = 8.5
if nota >= 7:
    print("Aprovado!")
elif nota >= 5:
    print("Recuperação.")
else:
    print("Reprovado.")

# Repetição: tabuada do 7
for i in range(1, 11):
    print(f"7 x {i} = {7 * i}")
