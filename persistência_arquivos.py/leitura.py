while True:
    print("\n=== MENU DE JOGADORES ===")
    print("1 - Ver Jogadores Cadastrados")
    print("2 - Sair")
    
    opcao = input("Escolha uma opção: ").strip()

    if opcao == "1":
        print("\n--- Lista de Jogadores ---")
        try:
            # Abre e fecha o arquivo automaticamente com 'with'
            with open("jogadores.txt", "r", encoding="utf-8") as arquivo:
                conteudo = arquivo.read()

            if conteudo.strip() == "":
                print("Nenhum jogador cadastrado ainda.")
            else:
                print(conteudo)
        except FileNotFoundError:
            print("Nenhum jogador cadastrado ainda (arquivo não encontrado).")

    elif opcao == "2":
        print("\nSaindo do programa...")
        break

    else:
        print("\n❌ Opção inválida! Escolha 1 ou 2.")