def estatisticas(lista):
    maior = max(lista)
    menor = min(lista)
    soma = sum(lista)
    return maior, menor, soma

numeros = []

for i in range(5):
    n = float(input("Digite um número: "))
    numeros.append(n)

maior, menor, soma = estatisticas(numeros)

print("Maior:", maior)
print("Menor:", menor)
print("Soma:", soma)