def salvar_jogador(nome, pontuacao):
    """Salva o jogador e sua pontuação no arquivo jogadores.txt."""
    with open("jogadores.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(f"{nome};{pontuacao}\n")
    print(f"\n🎮 Jogador '{nome}' cadastrado com sucesso!\n")


def exibir_melhor_jogador():
    """Lê o arquivo e exibe o jogador com a maior pontuação."""
    maior_pontuacao = None
    melhor_jogador = ""

    try:
        with open("jogadores.txt", "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                linha = linha.strip()
                if not linha:
                    continue
                
                # Separa o nome da pontuação usando o ';' como divisor
                nome, pts = linha.rsplit(";", 1)
                pontuacao = int(pts)

                if maior_pontuacao is None or pontuacao > maior_pontuacao:
                    maior_pontuacao = pontuacao
                    melhor_jogador = nome

        if melhor_jogador:
            print(f"\n🏆 MELHOR JOGADOR: {melhor_jogador} com {maior_pontuacao} pontos!\n")
        else:
            print("\n⚠️ Nenhum jogador encontrado no arquivo.\n")

    except FileNotFoundError:
        print("\n⚠️ O arquivo 'jogadores.txt' ainda não existe. Cadastre um jogador primeiro!\n")


def listar_jogadores():
    """Exibe todos os jogadores cadastrados."""
    try:
        with open("jogadores.txt", "r", encoding="utf-8") as arquivo:
            linhas = arquivo.readlines()
            
            if not linhas:
                print("\n⚠️ Nenhum jogador cadastrado ainda.\n")
                return

            print("\n📋 JOGADORES CADASTRADOS:")
            for linha in linhas:
                linha = linha.strip()
                if linha:
                    nome, pts = linha.rsplit(";", 1)
                    print(f"- {nome}: {pts} pontos")
            print()

    except FileNotFoundError:
        print("\n⚠️ O arquivo 'jogadores.txt' ainda não existe. Cadastre um jogador primeiro!\n")


def menu():
    """Exibe o menu principal do sistema."""
    while True:
        print("=== SISTEMA DE JOGADORES ===")
        print("1 - Cadastrar Novo Jogador")
        print("2 - Exibir Melhor Jogador")
        print("3 - Listar Todos os Jogadores")
        print("4 - Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            # Validação do nome (não aceita vazio nem o caractere ';')
            while True:
                nome = input("Digite o nome do jogador: ").strip()
                if nome and ";" not in nome:
                    break
                elif ";" in nome:
                    print("❌ Erro: O nome não pode conter o caractere ';'.")
                else:
                    print("❌ Erro: O nome não pode ser vazio. Tente novamente.")
            
            # Validação da pontuação (deve ser um número inteiro >= 0)
            while True:
                try:
                    pontuacao = int(input("Digite a pontuação inicial: ").strip())
                    if pontuacao >= 0:
                        break
                    print("❌ Erro: A pontuação deve ser zero ou positiva.")
                except ValueError:
                    print("❌ Erro: Digite um número inteiro válido.")

            salvar_jogador(nome, pontuacao)

        elif opcao == "2":
            exibir_melhor_jogador()

        elif opcao == "3":
            listar_jogadores()

        elif opcao == "4":
            print("\nSaindo do programa. Até logo!")
            break
            
        else:
            print("\n❌ Opção inválida! Tente novamente.\n")


if __name__ == "__main__":
    menu()