def main():
    print("--- MENU DE OPÇÕES ---")
    print("1. Gerar Tabuada")
    print("2. Calcular Combustível")
    opcao = input("Escolha uma opção (1 ou 2): ")

    if opcao == '1':
        # --- Lógica da Tabuada ---
        n = int(input("\nDigite um número inteiro positivo: "))
        print(f"Tabuada de {n}:")
        for i in range(1, 11):
            print(f"{i} X {n} = {i * n}")

    elif opcao == '2':
        # --- Lógica do Posto de Combustível ---
        litros = float(input("\nQuantidade de litros: "))
        tipo = input("Tipo (A-Álcool / G-Gasolina): ").upper()

        preco_base = 0
        desconto = 0

        if tipo == 'A':
            preco_base = 2.19
            desconto = 0.03 if litros <= 20 else 0.05
        elif tipo == 'G':
            preco_base = 2.99
            desconto = 0.04 if litros <= 20 else 0.06
        else:
            print("Tipo inválido!")
            return
        valor_total = litros * preco_base * (1 - desconto)
        print(f"Valor a ser pago: R$ {valor_total:.2f}")

    else:
        print("Opção inválida.")
if __name__ == "__main__":
    main()

