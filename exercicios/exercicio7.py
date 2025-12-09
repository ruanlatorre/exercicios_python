qtd_numeros = int(input("Digite a quantidade de numeros: ")) 
total = 0

for i in range(0, qtd_numeros):
    numeros_a_somar = int(input("Digite os numeros a fazer a media: "))
    total += numeros_a_somar
    

print(f"A média dos numeros é de {total/qtd_numeros}")