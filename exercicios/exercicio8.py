numeros_pares = 0  # 1. Inicializa o contador FORA do loop

for i in range(1, 6):
    # O f-string ajuda a mostrar qual número está sendo pedido (1º, 2º, etc)
    entrada = int(input(f"Digite o {i}º número para verificar: "))

    if entrada % 2 == 0:
        print("Este número é par.")
        numeros_pares += 1  # 2. Incrementa o contador em vez de usar append
    else:
        print("Este número é ímpar.")

print("---")
print(f"A quantidade de números pares é: {numeros_pares}")