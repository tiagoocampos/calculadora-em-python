print("Calculadora simples Python")

while True:
    
    try:
        numero1 = float(input("Digite o primeiro número: "))
        numero2 = float(input("Digite o segundo número: "))
    except ValueError:
        print("Por favor, insira números válidos.")
        continue

    operacao = input('''Escolha a operação:
    + para adição
    - para subtração
    * para multiplicação
    / para divisão
    ou digite "sair" para encerrar    ''')

    resultado = None

    if operacao == "+":
        resultado = numero1 + numero2
    elif operacao == "-":
        resultado = numero1 - numero2
    elif operacao == "*":
        resultado = numero1 * numero2
    elif operacao == "/":
        if numero2 == 0:
            print("Erro: Divisão por zero não é permitida.")
        else:
            resultado = numero1 / numero2
    elif operacao == "sair" or operacao == "Sair":
        print("Encerrando a calculadora. Até mais!...")
        break
    else:
        print("Operação inválida. Tente novamente.")

    if resultado is not None:
        print("O resultado é: ", resultado)

    calcular_novamente = input("Deseja realizar outro cálculo? (s/n): ")
    if calcular_novamente != "s" and calcular_novamente != "S":
        print("Encerrando a calculadora. Até mais!...")
        break
