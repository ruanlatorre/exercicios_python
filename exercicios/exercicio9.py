import os
import sys

usuario = input("Digite seu nome: ")
senha_correta = "123456"
chave_original = "ruan123"

# O saldo fica fora do loop para não zerar a cada volta
saldo = 0.0 
i = 3 

while True:
    senha_digitada = input("\nDigite a senha para acessar a conta: ")

    if senha_digitada == senha_correta:
        print(f"Bem vindo ao banco, {usuario}!")
        
        # Loop infinito das operações bancárias
        while True:
            print(f"\n--- SALDO ATUAL: R$ {saldo:.2f} ---")
            
            # Sem try/catch, se digitar letra aqui o programa fecha com erro
            operacao = int(input("Digite a operação: \n 1. Deposito \n 2. Retirada \n 3. Fazer um pix \n 4. Sair \nOpção: "))

            match operacao:
                case 1:
                    valor = float(input("Digite o valor para depósito: "))
                    # Aqui somamos ao saldo que já existe
                    saldo += valor 
                    print(f"Depósito realizado! Novo saldo: {saldo:.2f}")

                case 2:
                    valor = float(input("Digite o valor para retirada: "))
                    # Verifica se tem dinheiro antes de sacar
                    if valor <= saldo:
                        saldo -= valor
                        print(f"Retirada realizada! Novo saldo: {saldo:.2f}")
                    else:
                        print("Saldo insuficiente para esta retirada.")

                case 3:
                    valor_pix = float(input("Digite o valor para fazer o pix: "))
                    chave_pix = input("Digite a chave pix: ")
                    
                    if chave_original == chave_pix:
                        if valor_pix <= saldo:
                            saldo -= valor_pix
                            print(f"Pix realizado com sucesso! Novo saldo: {saldo:.2f}")
                        else:
                            print("Saldo insuficiente para o Pix.")
                    else:
                        print("Chave Pix incorreta.")

                case 4:
                    print("Saindo do sistema... Até logo!")
                    sys.exit() # Encerra o programa completamente
                
                case _:
                    print("Opção inválida.")
                    
    else:
        # Lógica de tentativas de senha
        i -= 1
        print(f"Senha incorreta! Você tem {i} tentativas restantes.")

        if i == 0:
            print("Senha bloqueada! Por favor, dirija-se a um dos nossos caixas!")
            break




sssss