valor_camisa = float(input('Digite quantas camisas você deseja: '))

if valor_camisa <= 5:
    print(f"O valor a ser pago é {(valor_camisa * 12.50) - ((valor_camisa * 12.50) * 3) / 100}")

if valor_camisa > 5 and valor_camisa <= 10:
    print(f"O valor a ser pago é {(valor_camisa * 12.50) - ((valor_camisa * 12.50) * 5) / 100}")

if valor_camisa > 10:
    print(f"O valor a ser pago é {(valor_camisa * 12.50) - ((valor_camisa * 12.50) * 7) / 100}")